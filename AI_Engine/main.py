import cv2
import asyncio
import threading
import torch
import requests
import time
import os
from urllib.parse import unquote
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from ultralytics import YOLO
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = FastAPI(title="SENTINEL AI Engine Turbo")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configuration from environment
DEVICE = os.getenv("DEVICE", "cuda" if torch.cuda.is_available() else "cpu")
if DEVICE == "auto":
    DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

print(f"[SENTINEL AI] Hardware Acceleration: {DEVICE}")

# Load YOLOv8s optimized for speed
MODEL_PATH = os.getenv("MODEL_PATH", "yolov8s.pt")
model = YOLO(MODEL_PATH)
model.to(DEVICE)

# Backend configuration
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:5000")
LOG_BREACH_ENDPOINT = os.getenv("LOG_BREACH_ENDPOINT", "/api/logs/breach")

class ActiveCamera:
    def __init__(self, src):
        self.src = int(src) if str(src).isdigit() else str(src)
        self.cap = None
        self.latest_frame = None
        self.running = True
        self.lock = threading.Lock()
        self.thread = None
        self.retry_count = 0
        self.max_retries = 10
        self.is_connected = False
        self.last_frame_time = time.time()

    def _open_capture(self):
        """Attempt to open camera capture with retry logic"""
        if self.cap is not None:
            try:
                self.cap.release()
            except:
                pass
            self.cap = None

        self.cap = cv2.VideoCapture(self.src)
        if self.cap.isOpened():
            self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
            self.is_connected = True
            self.retry_count = 0
            print(f"[Camera] Successfully opened: {self.src}")
            return True
        else:
            self.is_connected = False
            self.retry_count += 1
            print(f"[Camera] Failed to open: {self.src} (attempt {self.retry_count}/{self.max_retries})")
            return False

    def _capture_loop(self):
        """Main capture loop with error handling and reconnection"""
        while self.running:
            try:
                if self.cap is None or not self.cap.isOpened():
                    if self.retry_count >= self.max_retries:
                        print(f"[Camera] Max retries reached for {self.src}, waiting before retry")
                        threading.Event().wait(5.0)
                        self.retry_count = 0  # Reset for next cycle
                    if not self._open_capture():
                        threading.Event().wait(1.0)
                        continue

                success, frame = self.cap.read()
                if success:
                    with self.lock:
                        self.latest_frame = frame
                        self.last_frame_time = time.time()
                else:
                    print(f"[Camera] Read failed for {self.src}, attempting reconnect")
                    self.is_connected = False
                    threading.Event().wait(0.5)
                    # Force reconnection on next iteration
                    if self.cap:
                        self.cap.release()
                        self.cap = None
            except Exception as e:
                print(f"[Camera Error] {self.src}: {e}")
                self.is_connected = False
                threading.Event().wait(1.0)

    def start(self):
        """Start the camera capture thread"""
        self.thread = threading.Thread(target=self._capture_loop, daemon=True)
        self.thread.start()
        return self

    def get_latest_frame(self):
        """Get the latest frame if available"""
        with self.lock:
            if self.latest_frame is not None:
                return self.latest_frame.copy()
            return None

    def is_frame_fresh(self, timeout_seconds=2.0):
        """Check if the latest frame is recent enough"""
        return (time.time() - self.last_frame_time) < timeout_seconds

    def stop(self):
        """Stop the camera and release resources"""
        self.running = False
        if self.cap is not None and self.cap.isOpened():
            try:
                self.cap.release()
            except:
                pass
        if self.thread and self.thread.is_alive():
            self.thread.join(timeout=1.0)

def log_breach_event(camera_name, identity, confidence, behavior_desc, track_id):
    payload = {
        "cameraName": camera_name,
        "identity": f"{identity} [ID: #{track_id}]",
        "confidence": int(confidence * 100),
        "behavior": f"Perimeter violation verified. Object ID #{track_id} detected: {behavior_desc}.",
        "timestamp": time.strftime('%Y-%m-%dT%H:%M:%SZ')
    }
    try:
        requests.post(f"{BACKEND_URL}{LOG_BREACH_ENDPOINT}", json=payload, timeout=1.0)
    except Exception as e:
        print(f"[DB ERROR] Sync failed: {e}")

class CameraStreamManager:
    def __init__(self):
        self.streams = {}
        self.lock = threading.Lock()
        self.cleanup_interval = 60  # seconds
        self.last_cleanup = time.time()

    def get_stream(self, source):
        """Get or create a camera stream"""
        with self.lock:
            if source not in self.streams:
                try:
                    self.streams[source] = ActiveCamera(source).start()
                    print(f"[Stream Manager] Created new stream for: {source}")
                except Exception as e:
                    print(f"[Stream Manager] Failed to create stream for {source}: {e}")
                    raise
            else:
                # Check if stream is still healthy
                stream = self.streams[source]
                if not stream.is_connected and stream.retry_count >= stream.max_retries:
                    print(f"[Stream Manager] Stream unhealthy, recreating: {source}")
                    stream.stop()
                    self.streams[source] = ActiveCamera(source).start()
            return self.streams.get(source)

    def remove_stream(self, source):
        """Remove and cleanup a stream"""
        with self.lock:
            if source in self.streams:
                try:
                    self.streams[source].stop()
                    del self.streams[source]
                    print(f"[Stream Manager] Removed stream: {source}")
                except Exception as e:
                    print(f"[Stream Manager] Error removing stream {source}: {e}")

    def cleanup_inactive_streams(self):
        """Cleanup streams that haven't sent frames recently"""
        current_time = time.time()
        if current_time - self.last_cleanup < self.cleanup_interval:
            return

        with self.lock:
            inactive_sources = []
            for source, stream in self.streams.items():
                if not stream.is_frame_fresh(timeout_seconds=10.0):
                    inactive_sources.append(source)

            for source in inactive_sources:
                print(f"[Stream Manager] Cleaning up inactive stream: {source}")
                try:
                    self.streams[source].stop()
                    del self.streams[source]
                except Exception as e:
                    print(f"[Stream Manager] Error cleaning up {source}: {e}")

            self.last_cleanup = current_time
            print(f"[Stream Manager] Cleanup complete. Active streams: {len(self.streams)}")

    def get_stats(self):
        """Get statistics about active streams"""
        with self.lock:
            return {
                "total_streams": len(self.streams),
                "streams": {
                    source: {
                        "connected": stream.is_connected,
                        "retry_count": stream.retry_count,
                        "last_frame_age": time.time() - stream.last_frame_time
                    }
                    for source, stream in self.streams.items()
                }
            }

camera_manager = CameraStreamManager()

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint for monitoring"""
    return {
        "status": "healthy",
        "device": DEVICE,
        "model": MODEL_PATH,
        "streams": camera_manager.get_stats()
    }

@app.get("/stats")
async def get_stats():
    """Get detailed statistics"""
    return {
        "device": DEVICE,
        "model": MODEL_PATH,
        "backend_url": BACKEND_URL,
        "streams": camera_manager.get_stats()
    }

@app.websocket("/ws/stream/{camera_id}")
async def video_stream(websocket: WebSocket, camera_id: str):
    await websocket.accept()

    query_url = websocket.query_params.get("url")
    if camera_id == "cam_local_01":
        source = 0
    elif query_url:
        source = unquote(query_url)
    else:
        await websocket.close()
        return

    try:
        cam = camera_manager.get_stream(source)
        if cam is None:
            print(f"[WebSocket] Failed to get stream for camera {camera_id}")
            await websocket.close()
            return
    except Exception as e:
        print(f"[WebSocket] Error getting stream for {camera_id}: {e}")
        await websocket.close()
        return

    latest_detections = []
    is_inferring = False
    inference_errors = 0
    max_inference_errors = 5

    def run_inference(frame_to_process, target_w, target_h):
        nonlocal latest_detections, is_inferring, inference_errors
        try:
            # Track inference start time for performance monitoring
            start_time = time.time()

            # Optimized inference resolution from environment
            infer_res = int(os.getenv("INFERENCE_RESOLUTION", "512"))
            infer_frame = cv2.resize(frame_to_process, (infer_res, infer_res))

            # Configuration from environment
            conf_thresh = float(os.getenv("CONFIDENCE_THRESHOLD", "0.3"))
            iou_thresh = float(os.getenv("IOU_THRESHOLD", "0.45"))
            target_classes = [int(x) for x in os.getenv("TARGET_CLASSES", "0").split(",")]
            tracker_config = os.getenv("TRACKER_CONFIG", "botsort.yaml")
            persist_tracking = os.getenv("PERSIST_TRACKING", "true").lower() == "true"

            results = model.track(
                infer_frame,
                persist=persist_tracking,
                tracker=tracker_config,
                conf=conf_thresh,
                iou=iou_thresh,
                classes=target_classes,
                verbose=False,
                device=DEVICE
            )

            scale_x = target_w / infer_res
            scale_y = target_h / infer_res

            dets = []
            for r in results:
                boxes = r.boxes
                for i, box in enumerate(boxes):
                    conf = float(box.conf[0])
                    x1, y1, x2, y2 = box.xyxy[0].tolist()
                    track_id = int(box.id[0]) if box.id is not None else (i + 100)

                    scaled_x1 = round(x1 * scale_x, 1)
                    scaled_y1 = round(y1 * scale_y, 1)
                    scaled_x2 = round(x2 * scale_x, 1)
                    scaled_y2 = round(y2 * scale_y, 1)

                    dets.append({
                        "bbox": [scaled_x1, scaled_y1, scaled_x2, scaled_y2],
                        "confidence": round(conf, 2),
                        "track_id": track_id,
                        "label": f"ID #{track_id}"
                    })
            latest_detections = dets
            inference_errors = 0  # Reset error count on success

            # Track completion time for performance monitoring
            run_inference.last_completion = time.time()
            inference_time = run_inference.last_completion - start_time
            if inference_time > 0.1:  # If inference takes > 100ms, log warning
                print(f"[Inference] Slow inference detected: {inference_time*1000:.1f}ms")

        except Exception as e:
            inference_errors += 1
            print(f"[Inference Error] ({inference_errors}/{max_inference_errors}): {e}")
            if inference_errors >= max_inference_errors:
                print(f"[Inference] Too many errors, disabling inference for this session")
                latest_detections = []
        finally:
            is_inferring = False

    try:
        frame_count = 0
        last_cleanup_time = time.time()

        while True:
            frame = cam.get_latest_frame()
            if frame is None:
                await asyncio.sleep(0.01)
                continue

            # Check if frame is too old (camera might be stuck)
            if not cam.is_frame_fresh(timeout_seconds=5.0):
                print(f"[WebSocket] Frame is stale for {camera_id}, waiting for fresh frame")
                await asyncio.sleep(0.1)
                continue

            orig_h, orig_w = frame.shape[:2]
            target_w = int(os.getenv("DISPLAY_WIDTH", "640"))
            target_h = int((target_w / orig_w) * orig_h)
            display_frame = cv2.resize(frame, (target_w, target_h))

            # Trigger background inference without blocking the live stream loop
            if not is_inferring and inference_errors < max_inference_errors:
                is_inferring = True
                threading.Thread(
                    target=run_inference,
                    args=(display_frame, target_w, target_h),
                    daemon=True
                ).start()

            # Encode frame with quality from environment
            jpeg_quality = int(os.getenv("JPEG_QUALITY", "75"))
            success, buffer = cv2.imencode('.jpg', display_frame, [cv2.IMWRITE_JPEG_QUALITY, jpeg_quality])
            if not success:
                print(f"[WebSocket] Failed to encode frame for {camera_id}")
                await asyncio.sleep(0.01)
                continue

            try:
                await websocket.send_bytes(buffer.tobytes())
                await websocket.send_json({
                    "camera_id": camera_id,
                    "detections": latest_detections,
                    "frame_size": [target_w, target_h],
                    "timestamp": time.time()
                })
            except Exception as e:
                print(f"[WebSocket] Send error for {camera_id}: {e}")
                break

            # Periodic cleanup of inactive streams
            current_time = time.time()
            if current_time - last_cleanup_time > 60:
                camera_manager.cleanup_inactive_streams()
                last_cleanup_time = current_time

            # Adaptive frame rate based on performance
            frame_rate = float(os.getenv("FRAME_RATE", "30"))
            # If inference is slow, reduce frame rate to prevent queue buildup
            if inference_errors > 0 or (time.time() - getattr(run_inference, 'last_completion', 0) > 0.1):
                frame_rate = min(frame_rate, 15)

            await asyncio.sleep(1.0 / frame_rate)

            frame_count += 1
            if frame_count % 300 == 0:  # Log every ~10 seconds at 30fps
                print(f"[WebSocket] {camera_id}: Sent {frame_count} frames, detections: {len(latest_detections)}")

    except WebSocketDisconnect:
        print(f"[SENTINEL AI] Disconnected: {camera_id}")
    except Exception as e:
        print(f"[WebSocket Error] {camera_id}: {e}")
    finally:
        # Don't remove the stream immediately - other clients might be using it
        # The cleanup mechanism will handle inactive streams
        print(f"[WebSocket] Session ended for {camera_id}")

if __name__ == "__main__":
    import uvicorn
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run(app, host=host, port=port)