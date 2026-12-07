# Vercel Deployment Guide for SENTINEL AI

## ⚠️ Important: Architecture Limitations

Vercel is **frontend-only** and **serverless functions**. Your SENTINEL AI system has:
- ✅ **Frontend** (React) → Can be hosted on Vercel
- ❌ **Backend** (Node.js/Express) → Needs a server (Vercel Functions have limits)
- ❌ **AI Engine** (Python/FastAPI + YOLO) → Needs GPU/CPU server
- ❌ **MongoDB** → Needs a database service

## 🎯 Recommended Architecture

### Option 1: Hybrid Deployment (Recommended)
- **Frontend**: Vercel
- **Backend**: Railway / Render / Heroku
- **AI Engine**: Railway / Render / DigitalOcean / AWS
- **Database**: MongoDB Atlas (free tier available)

### Option 2: Full Cloud Deployment
- **Frontend**: Vercel
- **Backend + AI Engine**: AWS / GCP / Azure
- **Database**: MongoDB Atlas

### Option 3: VPS Deployment
- **Everything**: DigitalOcean / Linode / Hetzner VPS
- Use Docker Compose (already configured)

## 🚀 Step-by-Step Vercel Deployment

### Step 1: Prepare Frontend for Vercel

The frontend is already configured for Vercel with:
- `vercel.json` - Vercel configuration
- Environment variables support
- SPA routing configured

### Step 2: Deploy Frontend to Vercel

1. **Install Vercel CLI**
```bash
npm i -g vercel
```

2. **Navigate to Frontend directory**
```bash
cd Frontend
```

3. **Deploy to Vercel**
```bash
vercel
```

4. **Follow the prompts**
- Link to existing project or create new
- Set up and deploy

5. **Add Environment Variables**

Go to Vercel Dashboard → Your Project → Settings → Environment Variables

Add these variables:
```
VITE_API_URL=https://your-backend-url.com
VITE_WS_URL=wss://your-ai-engine-url.com
VITE_APP_NAME=SENTINEL AI
```

### Step 3: Deploy Backend (Railway/Render)

#### Option A: Railway (Recommended)

1. **Go to Railway.app**
2. **Create New Project**
3. **Deploy from GitHub**
4. **Select Backend folder**
5. **Add Environment Variables**:
```
PORT=5000
MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/cctvdb
JWT_SECRET=your_super_secret_key
NODE_ENV=production
ALLOWED_ORIGINS=https://your-frontend.vercel.app
```

#### Option B: Render

1. **Go to Render.com**
2. **Create New Web Service**
3. **Connect GitHub repository**
4. **Configure**:
   - Build Command: `npm install`
   - Start Command: `node server.js`
   - Environment: Node
5. **Add Environment Variables** (same as Railway)

### Step 4: Deploy AI Engine

#### Option A: Railway (Same as Backend)

1. **Create New Service** in Railway
2. **Deploy from GitHub**
3. **Select AI_Engine folder**
4. **Add Environment Variables**:
```
HOST=0.0.0.0
PORT=8000
BACKEND_URL=https://your-backend.railway.app
MODEL_PATH=yolov8s.pt
DEVICE=auto
FRAME_RATE=30
JPEG_QUALITY=75
```

#### Option B: DigitalOcean App Platform

1. **Go to DigitalOcean**
2. **Create App**
3. **Deploy from GitHub**
4. **Select AI_Engine folder**
5. **Configure environment variables**

### Step 5: Set Up MongoDB Atlas

1. **Go to MongoDB Atlas**
2. **Create Free Cluster**
3. **Create Database User**
4. **Get Connection String**
5. **Update Backend environment variables** with MongoDB URI

## 🔧 Alternative: Serverless Backend (Vercel Functions)

If you want to keep everything on Vercel, you can convert the backend to serverless functions, but this has limitations:

### Limitations:
- ❌ No persistent WebSocket connections
- ❌ 10-second execution limit (Hobby) / 60-second (Pro)
- ❌ Limited CPU/memory
- ❌ Cannot run YOLO/AI models

### Conversion Steps:

1. **Create API routes in Frontend**
```javascript
// Frontend/api/logs.js
export default async function handler(req, res) {
  // Your API logic here
}
```

2. **Move backend logic to serverless functions**
3. **Use external services for AI** (like Replicate, Hugging Face)

**Not recommended** for this use case due to AI requirements.

## 📋 Recommended Free Tier Setup

### Frontend: Vercel (Free)
- Unlimited bandwidth
- Automatic HTTPS
- Global CDN

### Backend: Railway (Free $5 credit)
- 512MB RAM
- Enough for API server

### AI Engine: Railway or Render (Free tier)
- May need paid tier for AI workloads
- Consider DigitalOcean ($5/month droplet)

### Database: MongoDB Atlas (Free)
- 512MB storage
- Shared cluster

## 🔐 Security Considerations

1. **Environment Variables**: Never commit secrets
2. **CORS**: Configure allowed origins properly
3. **HTTPS**: All services should use HTTPS
4. **API Keys**: Use strong JWT secrets
5. **Rate Limiting**: Implement on backend

## 🧪 Testing the Deployment

1. **Test Frontend**: Visit your Vercel URL
2. **Test Backend**: Visit `https://your-backend-url.com/health`
3. **Test AI Engine**: Visit `https://your-ai-engine-url.com/health`
4. **Test Full Flow**: Try connecting a camera

## 🐛 Troubleshooting

### CORS Errors
- Check `ALLOWED_ORIGINS` in backend environment
- Include your Vercel domain

### WebSocket Connection Failed
- Ensure AI Engine supports WebSocket
- Check `VITE_WS_URL` uses `wss://` for HTTPS
- Verify firewall allows WebSocket connections

### AI Detection Not Working
- Check AI Engine logs
- Verify model file exists
- Check GPU/CPU availability

## 📊 Cost Estimate (Free Tier)

- **Vercel**: $0 (free tier)
- **Railway**: $0-$5/month
- **MongoDB Atlas**: $0 (free tier)
- **Total**: $0-$5/month

## 🎯 Next Steps

1. Deploy Frontend to Vercel
2. Choose backend hosting (Railway recommended)
3. Set up MongoDB Atlas
4. Configure environment variables
5. Test the full stack
6. Set up custom domain (optional)

## 📞 Need Help?

- Vercel Docs: https://vercel.com/docs
- Railway Docs: https://docs.railway.app
- MongoDB Atlas: https://www.mongodb.com/docs/atlas
