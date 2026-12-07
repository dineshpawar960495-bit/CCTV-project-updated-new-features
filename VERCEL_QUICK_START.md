# 🚀 Vercel Deployment Guide - SENTINEL AI

## 📋 Prerequisites

Before deploying, you need:
- ✅ Node.js 18+ installed
- ✅ Vercel account (free at vercel.com)
- ✅ GitHub account (for connecting repository)
- ✅ Backend hosting (Railway, Render, or Heroku)
- ✅ AI Engine hosting (Railway, Render, or DigitalOcean)
- ✅ MongoDB Atlas account (free tier)

## 🎯 Step-by-Step Deployment

### Step 1: Deploy Frontend to Vercel

#### Option A: Using Vercel CLI (Recommended)

```bash
# 1. Install Vercel CLI
npm i -g vercel

# 2. Navigate to Frontend directory
cd Frontend

# 3. Create .env file with your backend URLs
cp .env.production.example .env
# Edit .env with your actual URLs:
# VITE_API_URL=https://your-backend.railway.app
# VITE_WS_URL=wss://your-ai-engine.railway.app
# VITE_APP_NAME=SENTINEL AI

# 4. Deploy to Vercel
vercel

# 5. Follow the prompts:
# - ? Set up and deploy? Yes
# - ? Which scope? (select your account)
# - ? Link to existing project? No
# - ? What's your project's name? sentinel-ai-frontend
# - ? In which directory is your code located? ./
# - ? Want to override the settings? No
```

#### Option B: Using Vercel Dashboard

1. **Go to vercel.com** and sign in
2. **Click "Add New"** → **"Project"**
3. **Import Git Repository**
4. **Select your repository**
5. **Configure Project**:
   - Framework Preset: Vite
   - Root Directory: `Frontend`
   - Build Command: `npm run build`
   - Output Directory: `dist`
   - Install Command: `npm install`
6. **Add Environment Variables**:
   ```
   VITE_API_URL=https://your-backend.railway.app
   VITE_WS_URL=wss://your-ai-engine.railway.app
   VITE_APP_NAME=SENTINEL AI
   ```
7. **Click "Deploy"**

### Step 2: Deploy Backend to Railway

#### Railway Deployment

1. **Go to railway.app** and sign in
2. **Click "New Project"**
3. **Select "Deploy from GitHub repo"**
4. **Choose your repository**
5. **Configure Service**:
   - Service Name: `sentinel-backend`
   - Root Directory: `Backend`
   - Build Command: `npm install`
   - Start Command: `node server.js`
6. **Add Environment Variables**:
   ```
   PORT=5000
   MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/cctvdb
   JWT_SECRET=your_super_secret_key_here
   NODE_ENV=production
   ALLOWED_ORIGINS=https://your-frontend.vercel.app
   ```
7. **Click "Deploy"**
8. **Copy the deployment URL** (e.g., `https://sentinel-backend.up.railway.app`)

### Step 3: Deploy AI Engine to Railway

#### Railway Deployment

1. **Go to railway.app**
2. **Click "New Project"** → **"Deploy from GitHub repo"**
3. **Select same repository**
4. **Configure Service**:
   - Service Name: `sentinel-ai-engine`
   - Root Directory: `AI_Engine`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python main.py`
5. **Add Environment Variables**:
   ```
   HOST=0.0.0.0
   PORT=8000
   BACKEND_URL=https://your-backend.railway.app
   MODEL_PATH=yolov8s.pt
   DEVICE=auto
   CONFIDENCE_THRESHOLD=0.3
   IOU_THRESHOLD=0.45
   TARGET_CLASSES=0
   INFERENCE_RESOLUTION=512
   DISPLAY_WIDTH=640
   JPEG_QUALITY=75
   FRAME_RATE=30
   TRACKER_CONFIG=botsort.yaml
   PERSIST_TRACKING=true
   ```
6. **Click "Deploy"**
7. **Copy the deployment URL** (e.g., `https://sentinel-ai-engine.up.railway.app`)

### Step 4: Set Up MongoDB Atlas

1. **Go to mongodb.com/atlas**
2. **Create Free Account**
3. **Create New Project**
4. **Create Cluster** (Free M0 tier)
5. **Create Database User**:
   - Username: `sentinel_admin`
   - Password: (generate strong password)
   - Database Access: Read and write to any database
6. **Whitelist IP Address**: `0.0.0.0/0` (for Railway)
7. **Get Connection String**:
   ```
   mongodb+srv://sentinel_admin:password@cluster0.mongodb.net/cctvdb?retryWrites=true&w=majority
   ```
8. **Update Backend environment variables** with this URI

### Step 5: Update Frontend Environment Variables

1. **Go to Vercel Dashboard**
2. **Select your project**
3. **Go to Settings** → **Environment Variables**
4. **Update variables**:
   ```
   VITE_API_URL=https://your-backend.railway.app
   VITE_WS_URL=wss://your-ai-engine.railway.app
   VITE_APP_NAME=SENTINEL AI
   ```
5. **Redeploy** (Vercel will automatically rebuild)

## 🔧 Alternative: Render Deployment

### Backend on Render

1. **Go to render.com**
2. **Click "New"** → **"Web Service"**
3. **Connect GitHub repository**
4. **Configure**:
   - Name: `sentinel-backend`
   - Root Directory: `Backend`
   - Build Command: `npm install`
   - Start Command: `node server.js`
   - Environment: Node
5. **Add Environment Variables** (same as Railway)
6. **Deploy**

### AI Engine on Render

1. **Create another Web Service**
2. **Root Directory**: `AI_Engine`
3. **Build Command**: `pip install -r requirements.txt`
4. **Start Command**: `python main.py`
5. **Environment**: Python 3
6. **Add Environment Variables** (same as Railway)
7. **Deploy**

## 🧪 Testing Your Deployment

### 1. Test Health Endpoints

```bash
# Backend
curl https://your-backend.railway.app/health

# AI Engine
curl https://your-ai-engine.railway.app/health

# Frontend
curl https://your-frontend.vercel.app
```

### 2. Test Full Stack

1. **Open your Vercel URL** in browser
2. **Try to register/login**
3. **Navigate to Hardware Management**
4. **Add a camera URL**
5. **Check if AI detection works**

### 3. Check Logs

- **Vercel**: Dashboard → Deployments → Logs
- **Railway**: Dashboard → Service → Logs
- **Render**: Dashboard → Service → Logs

## 🐛 Troubleshooting

### Issue: CORS Errors

**Solution**: Add your Vercel domain to backend `ALLOWED_ORIGINS`:
```
ALLOWED_ORIGINS=https://your-frontend.vercel.app,https://your-custom-domain.com
```

### Issue: WebSocket Connection Failed

**Solution**:
1. Check `VITE_WS_URL` uses `wss://` (not `ws://`)
2. Verify AI Engine is running
3. Check firewall allows WebSocket connections
4. Check browser console for errors

### Issue: AI Detection Not Working

**Solution**:
1. Check AI Engine logs for errors
2. Verify model file `yolov8s.pt` exists
3. Check CPU/GPU availability
4. Adjust confidence threshold in environment variables
5. Ensure backend URL is correct in AI Engine

### Issue: MongoDB Connection Failed

**Solution**:
1. Verify MongoDB URI is correct
2. Check IP whitelist in MongoDB Atlas
3. Ensure database user has correct permissions
4. Check backend logs for connection errors

## 📊 Cost Breakdown

### Free Tier Setup
- **Vercel**: $0 (unlimited bandwidth)
- **Railway**: $0-$5/month (free tier available)
- **MongoDB Atlas**: $0 (512MB free)
- **Total**: $0-$5/month

### Paid Setup (Better Performance)
- **Vercel Pro**: $20/month
- **Railway**: $5-20/month
- **MongoDB Atlas**: $9/month (M10 tier)
- **Total**: $34-49/month

## 🎉 Success Checklist

- [ ] Frontend deployed to Vercel
- [ ] Backend deployed to Railway/Render
- [ ] AI Engine deployed to Railway/Render
- [ ] MongoDB Atlas cluster created
- [ ] Environment variables configured
- [ ] CORS configured correctly
- [ ] Health checks passing
- [ ] Camera streaming working
- [ ] AI detection working
- [ ] Custom domain configured (optional)

## 🔐 Security Best Practices

1. **Never commit `.env` files** to Git
2. **Use strong JWT secrets**
3. **Enable HTTPS** on all services
4. **Configure CORS** properly
5. **Use environment variables** for all secrets
6. **Set up rate limiting** on API endpoints
7. **Regular security updates**

## 📞 Need Help?

- **Vercel Docs**: https://vercel.com/docs
- **Railway Docs**: https://docs.railway.app
- **Render Docs**: https://render.com/docs
- **MongoDB Atlas**: https://www.mongodb.com/docs/atlas

## 🚀 Next Steps

1. **Custom Domain**: Add your domain to Vercel
2. **Monitoring**: Set up error tracking (Sentry)
3. **Analytics**: Add Google Analytics
4. **Backup**: Set up MongoDB backups
5. **Scaling**: Consider upgrading tiers as needed

---

**Happy Deploying! 🎉**
