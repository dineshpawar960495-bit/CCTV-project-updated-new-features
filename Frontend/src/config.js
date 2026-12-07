// Centralized configuration for SENTINEL AI
// Uses environment variables with fallbacks

// For production, these should be set in Vercel environment variables
export const config = {
  apiUrl: import.meta.env.VITE_API_URL || 'http://localhost:5000',
  wsUrl: import.meta.env.VITE_WS_URL || 'ws://localhost:8000',
  appName: import.meta.env.VITE_APP_NAME || 'SENTINEL AI'
};

// Helper to get the correct WebSocket protocol based on the page protocol
export const getWebSocketUrl = (path) => {
  const isSecure = window.location.protocol === 'https:';
  const wsProtocol = isSecure ? 'wss:' : 'ws:';

  // If using environment variable, convert http to ws if needed
  let baseUrl = config.wsUrl;
  if (baseUrl.startsWith('http')) {
    baseUrl = baseUrl.replace('http', 'ws');
  }

  return `${baseUrl}${path}`;
};

// WebSocket connection helper with reconnection logic and error handling
export class WebSocketManager {
  constructor(url, options = {}) {
    this.url = url;
    this.options = {
      reconnectInterval: options.reconnectInterval || 3000,
      maxReconnectAttempts: options.maxReconnectAttempts || 10,
      reconnectMultiplier: options.reconnectMultiplier || 1.5,
      maxReconnectDelay: options.maxReconnectDelay || 30000,
      ...options
    };
    this.ws = null;
    this.reconnectAttempts = 0;
    this.currentReconnectDelay = this.options.reconnectInterval;
    this.onMessage = null;
    this.onOpen = null;
    this.onClose = null;
    this.onError = null;
    this.shouldReconnect = true;
    this.fallbackMode = false;
    this.fallbackInterval = null;
  }

  connect() {
    try {
      this.ws = new WebSocket(this.url);
      this.ws.binaryType = 'blob';

      this.ws.onopen = () => {
        console.log('[WebSocket] Connected');
        this.reconnectAttempts = 0;
        this.currentReconnectDelay = this.options.reconnectInterval;
        this.fallbackMode = false;
        if (this.fallbackInterval) {
          clearInterval(this.fallbackInterval);
          this.fallbackInterval = null;
        }
        if (this.onOpen) this.onOpen();
      };

      this.ws.onclose = (event) => {
        console.log('[WebSocket] Disconnected', event.code, event.reason);
        if (this.onClose) this.onClose(event);

        if (this.shouldReconnect && this.reconnectAttempts < this.options.maxReconnectAttempts) {
          this.reconnectAttempts++;
          const delay = Math.min(
            this.currentReconnectDelay * Math.pow(this.options.reconnectMultiplier, this.reconnectAttempts - 1),
            this.options.maxReconnectDelay
          );
          console.log(`[WebSocket] Reconnecting... Attempt ${this.reconnectAttempts}/${this.options.maxReconnectAttempts} in ${delay}ms`);
          setTimeout(() => this.connect(), delay);
          this.currentReconnectDelay = delay;
        } else if (this.shouldReconnect && this.reconnectAttempts >= this.options.maxReconnectAttempts) {
          console.warn('[WebSocket] Max reconnect attempts reached. Entering fallback mode.');
          this.enterFallbackMode();
        }
      };

      this.ws.onerror = (error) => {
        console.error('[WebSocket] Error:', error);
        if (this.onError) this.onError(error);
      };

      this.ws.onmessage = (event) => {
        if (this.onMessage) this.onMessage(event);
      };
    } catch (error) {
      console.error('[WebSocket] Connection failed:', error);
      if (this.onError) this.onError(error);
      this.enterFallbackMode();
    }
  }

  enterFallbackMode() {
    this.fallbackMode = true;
    console.warn('[WebSocket] Fallback mode enabled - polling API instead');

    // Fallback: Poll HTTP API for status instead of WebSocket
    this.fallbackInterval = setInterval(async () => {
      try {
        const response = await fetch(`${config.apiUrl}/api/logs`);
        const data = await response.json();
        if (data.success && this.onMessage) {
          // Simulate WebSocket message format
          const mockEvent = {
            data: JSON.stringify({
              camera_id: 'fallback',
              detections: [],
              frame_size: [640, 480],
              fallback: true
            })
          };
          this.onMessage(mockEvent);
        }
      } catch (err) {
        console.error('[WebSocket] Fallback polling failed:', err);
      }
    }, 5000);

    if (this.onOpen) this.onOpen(); // Still notify that we're "connected" via fallback
  }

  send(data) {
    if (this.ws && this.ws.readyState === WebSocket.OPEN) {
      this.ws.send(data);
    }
  }

  close() {
    this.shouldReconnect = false;
    if (this.fallbackInterval) {
      clearInterval(this.fallbackInterval);
      this.fallbackInterval = null;
    }
    if (this.ws) {
      this.ws.close();
    }
  }

  setMessageHandler(handler) {
    this.onMessage = handler;
  }

  setOpenHandler(handler) {
    this.onOpen = handler;
  }

  setCloseHandler(handler) {
    this.onClose = handler;
  }

  setErrorHandler(handler) {
    this.onError = handler;
  }

  get isFallbackMode() {
    return this.fallbackMode;
  }
}
