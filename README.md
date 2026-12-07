# SENTINEL AI - Intelligent Surveillance System

A full-stack AI-powered surveillance system with real-time object detection, person tracking, and zone breach alerts.

## 🚀 Quick Deployment

### Deploy to Vercel (Frontend) + Railway (Backend/AI)

**Frontend (Vercel):**
```bash
cd Frontend
npm run build
vercel
```

**Backend & AI Engine (Railway):**
See [VERCEL_QUICK_START.md](VERCEL_QUICK_START.md) for detailed instructions.

**Full Deployment Guide:** [VERCEL_DEPLOYMENT.md](VERCEL_DEPLOYMENT.md)

## Features

- 🎥 **Real-time Video Streaming**: WebSocket-based live video feeds
- 🤖 **AI Object Detection**: YOLOv8 with person tracking
- 🚨 **Zone Breach Detection**: Custom polygon zones with real-time alerts
- 📊 **Threat Intelligence**: Live logs and analytics dashboard
- 📱 **Responsive Design**: Works on desktop, tablet, and mobile
- 🔒 **Secure Authentication**: JWT-based user authentication
- 🌐 **Multi-Camera Support**: Local webcam + IP cameras
- ⚡ **High Performance**: Optimized for real-time processing

## Tech Stack

### Frontend
- React 19 + Vite
- Styled Components
- React Router
- Axios
- Lucide Icons

### Backend
- Node.js + Express
- MongoDB + Mongoose
- JWT Authentication
- CORS enabled

### AI Engine
- Python + FastAPI
- YOLOv8 (Ultralytics)
- OpenCV
- WebSocket streaming
- BoTSORT tracker

## Quick Start

### Prerequisites
- Node.js 18+
- Python 3.11+
- MongoDB
- Docker (optional)

### Development Setup

1. **Clone the repository**
```bash
git clone <repository-url>
cd sentinel-ai
```

2. **Backend Setup**
```bash
cd Backend
npm install
cp .env.example .env  # Configure your environment
npm start
```

3. **AI Engine Setup**
```bash
cd AI_Engine
pip install -r requirements.txt
cp .env.example .env  # Configure your environment
python main.py
```

4. **Frontend Setup**
```bash
cd Frontend
npm install
cp .env.example .env  # Configure your environment
npm run dev
```

5. **Access the application**
- Frontend: http://localhost:5173
- Backend API: http://localhost:5000
- AI Engine: http://localhost:8000

### Docker Deployment

```bash
# Copy environment file
cp .env.production.example .env
# Edit .env with your values

# Start all services
docker-compose up -d
```

## Configuration

### Environment Variables

See `.env.production.example` for all available configuration options.

### Camera Setup

1. Access the frontend
2. Navigate to Hardware Management
3. Add IP cameras with RTSP/MJPEG URLs
4. Configure detection zones

## API Documentation

### Backend Endpoints

- `GET /health` - Health check
- `POST /api/logs/breach` - Log breach event
- `GET /api/logs` - Get all logs
- `POST /api/users/register` - Register user
- `POST /api/users/login` - Login user

### AI Engine Endpoints

- `GET /health` - Health check
- `GET /stats` - Get statistics
- `WS /ws/stream/{camera_id}` - WebSocket video stream

## Performance

- **Frame Rate**: Up to 30 FPS
- **Detection Resolution**: 512x512 (configurable)
- **Display Resolution**: 640px width (configurable)
- **Latency**: < 100ms for local webcam

## Troubleshooting

### Camera not working
- Check camera permissions
- Verify camera URL for IP cameras
- Check AI Engine logs

### AI detection issues
- Ensure model file `yolov8s.pt` exists
- Check GPU drivers if using CUDA
- Adjust confidence threshold

### Performance issues
- Reduce frame rate
- Lower inference resolution
- Use GPU acceleration

## Development

### Project Structure
```
sentinel-ai/
├── Frontend/          # React frontend
├── Backend/           # Node.js API
├── AI_Engine/         # Python AI engine
├── docker-compose.yml # Docker orchestration
├── DEPLOYMENT.md      # Production guide
└── README.md          # This file
```

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For issues and questions, please open an issue on GitHub.
