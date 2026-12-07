# SENTINEL AI - Quick Reference Card

## 🎯 What You Have

A full-stack AI surveillance system with:
- **Frontend**: React + Vite (can deploy to Vercel)
- **Backend**: Node.js + Express (needs server)
- **AI Engine**: Python + YOLO (needs server with CPU/GPU)
- **Database**: MongoDB (needs database service)

## 🚀 Deployment Options

### Option 1: Vercel + Railway + MongoDB Atlas (Recommended)

**Cost**: $0-$5/month

| Service | Platform | Cost |
|---------|----------|------|
| Frontend | Vercel | Free |
| Backend | Railway | Free tier |
| AI Engine | Railway | Free tier |
| Database | MongoDB Atlas | Free tier |

**Steps**:
1. Deploy Frontend to Vercel
2. Deploy Backend to Railway
3. Deploy AI Engine to Railway
4. Set up MongoDB Atlas
5. Configure environment variables

### Option 2: All on Railway

**Cost**: $5-20/month

- Everything on Railway
- Simpler setup
- Better for AI workloads

### Option 3: VPS (DigitalOcean/Linode)

**Cost**: $5-20/month

- Full control
- Use Docker Compose
- Best performance

## 📋 Quick Deployment Commands

### Frontend (Vercel)
```bash
cd Frontend
npm run build
vercel
```

### Backend (Railway)
1. Go to railway.app
2. New Project → Deploy from GitHub
3. Select Backend folder
4. Add environment variables

### AI Engine (Railway)
1. Go to railway.app
2. New Service → Deploy from GitHub
3. Select AI_Engine folder
4. Add environment variables

### Database (MongoDB Atlas)
1. Go to mongodb.com/atlas
2. Create free cluster
3. Get connection string
4. Update backend environment

## 🔧 Environment Variables

### Frontend (.env)
```
VITE_API_URL=https://your-backend.railway.app
VITE_WS_URL=wss://your-ai-engine.railway.app
VITE_APP_NAME=SENTINEL AI
```

### Backend (.env)
```
PORT=5000
MONGO_URI=mongodb+srv://user:pass@cluster.mongodb.net/cctvdb
JWT_SECRET=your_secret_key
NODE_ENV=production
ALLOWED_ORIGINS=https://your-frontend.vercel.app
```

### AI Engine (.env)
```
HOST=0.0.0.0
PORT=8000
BACKEND_URL=https://your-backend.railway.app
MODEL_PATH=yolov8s.pt
DEVICE=auto
FRAME_RATE=30
JPEG_QUALITY=75
```

## 🧪 Test Commands

### Health Checks
```bash
# Backend
curl https://your-backend.railway.app/health

# AI Engine
curl https://your-ai-engine.railway.app/health

# Frontend
curl https://your-frontend.vercel.app
```

### Local Health Check
```bash
chmod +x health-check.sh
./health-check.sh
```

## 🐛 Common Issues

### CORS Errors
- Add your Vercel domain to `ALLOWED_ORIGINS` in backend
- Example: `ALLOWED_ORIGINS=https://your-app.vercel.app`

### WebSocket Not Connecting
- Use `wss://` instead of `ws://` for HTTPS
- Check firewall allows WebSocket connections
- Verify AI Engine is running

### AI Detection Not Working
- Check AI Engine logs
- Verify model file exists
- Check CPU/GPU availability
- Adjust confidence threshold

## 📚 Documentation

- **Full Deployment Guide**: `VERCEL_DEPLOYMENT.md`
- **Production Guide**: `DEPLOYMENT.md`
- **Project README**: `README.md`

## 🆘 Need Help?

1. Check logs in your hosting platform
2. Review documentation files
3. Check browser console for errors
4. Verify environment variables are set correctly

## 🎉 Success Checklist

- [ ] Frontend deployed to Vercel
- [ ] Backend deployed to Railway/Render
- [ ] AI Engine deployed to Railway/Render
- [ ] MongoDB Atlas set up
- [ ] Environment variables configured
- [ ] CORS configured correctly
- [ ] Health checks passing
- [ ] Camera streaming working
- [ ] AI detection working
- [ ] Custom domain configured (optional)

## 📞 Support Resources

- Vercel: https://vercel.com/docs
- Railway: https://docs.railway.app
- MongoDB Atlas: https://www.mongodb.com/docs/atlas
- React: https://react.dev
- FastAPI: https://fastapi.tiangolo.com
