# 📋 Vercel Deployment Checklist

Use this checklist to ensure everything is ready for deployment.

## ✅ Pre-Deployment Checklist

### Frontend (Vercel)
- [ ] `.env.production.example` created and configured
- [ ] `vercel.json` configured correctly
- [ ] `package.json` has `vercel-build` script
- [ ] `vite.config.js` has environment variables configured
- [ ] Build test successful (`npm run build`)
- [ ] No hardcoded localhost URLs in code
- [ ] All components use `config.js` for API/WebSocket URLs
- [ ] WebSocket URLs use `getWebSocketUrl()` helper

### Backend (Railway/Render)
- [ ] `Dockerfile` created
- [ ] Environment variables documented
- [ ] Health check endpoint working (`/health`)
- [ ] CORS configured for production domains
- [ ] MongoDB connection string ready
- [ ] JWT secret generated (strong, random)
- [ ] Error handling implemented
- [ ] Graceful shutdown configured

### AI Engine (Railway/Render)
- [ ] `Dockerfile` created
- [ ] `requirements.txt` complete
- [ ] `botsort.yaml` tracker config created
- [ ] Environment variables documented
- [ ] Health check endpoint working (`/health`)
- [ ] Model file `yolov8s.pt` included
- [ ] WebSocket endpoint tested
- [ ] Error handling and retry logic implemented

### Database (MongoDB Atlas)
- [ ] Atlas account created
- [ ] Free cluster provisioned
- [ ] Database user created
- [ ] IP whitelist configured (0.0.0.0/0 for cloud)
- [ ] Connection string obtained
- [ ] Database name: `cctvdb`

## 🚀 Deployment Steps

### 1. Deploy Frontend to Vercel
- [ ] Install Vercel CLI: `npm i -g vercel`
- [ ] Navigate to Frontend: `cd Frontend`
- [ ] Create `.env` from example: `cp .env.production.example .env`
- [ ] Update `.env` with backend URLs
- [ ] Deploy: `vercel`
- [ ] Add environment variables in Vercel Dashboard
- [ ] Verify deployment URL works

### 2. Deploy Backend to Railway/Render
- [ ] Create new service/project
- [ ] Connect GitHub repository
- [ ] Set root directory to `Backend`
- [ ] Configure build/start commands
- [ ] Add all environment variables
- [ ] Deploy and wait for success
- [ ] Copy deployment URL
- [ ] Test health endpoint

### 3. Deploy AI Engine to Railway/Render
- [ ] Create new service/project
- [ ] Connect GitHub repository
- [ ] Set root directory to `AI_Engine`
- [ ] Configure build/start commands
- [ ] Add all environment variables
- [ ] Ensure model file is included
- [ ] Deploy and wait for success
- [ ] Copy deployment URL
- [ ] Test health endpoint

### 4. Set Up MongoDB Atlas
- [ ] Create Atlas account
- [ ] Create free cluster
- [ ] Create database user
- [ ] Whitelist IP addresses
- [ ] Get connection string
- [ ] Update backend environment variables
- [ ] Redeploy backend

### 5. Configure Cross-Service Communication
- [ ] Update Frontend `.env` with actual URLs
- [ ] Update Backend `.env` with MongoDB URI
- [ ] Update AI Engine `.env` with Backend URL
- [ ] Configure CORS in Backend for Vercel domain
- [ ] Redeploy all services

## 🧪 Testing Checklist

### Health Checks
- [ ] Backend: `curl https://your-backend.railway.app/health`
- [ ] AI Engine: `curl https://your-ai-engine.railway.app/health`
- [ ] Frontend: Visit Vercel URL

### Functionality Tests
- [ ] User registration works
- [ ] User login works
- [ ] Dashboard loads
- [ ] Hardware Management page loads
- [ ] Camera configuration works
- [ ] WebSocket connection establishes
- [ ] Video streaming works
- [ ] AI detection shows bounding boxes
- [ ] Zone breach detection works
- [ ] Threat Intelligence page loads
- [ ] Logs are being saved to database

### Performance Tests
- [ ] Page load time < 3 seconds
- [ ] Video stream is smooth (30 FPS)
- [ ] AI detection latency < 100ms
- [ ] No console errors
- [ ] Mobile responsive design works

## 🔧 Post-Deployment Configuration

### Environment Variables Verification
- [ ] Frontend: `VITE_API_URL`, `VITE_WS_URL`, `VITE_APP_NAME`
- [ ] Backend: `PORT`, `MONGO_URI`, `JWT_SECRET`, `NODE_ENV`, `ALLOWED_ORIGINS`
- [ ] AI Engine: `HOST`, `PORT`, `BACKEND_URL`, `MODEL_PATH`, `DEVICE`, etc.

### Security Configuration
- [ ] HTTPS enabled on all services
- [ ] CORS configured correctly
- [ ] JWT secret is strong and random
- [ ] MongoDB password is strong
- [ ] No sensitive data in code
- [ ] Environment variables not committed to Git

### Monitoring Setup
- [ ] Health check endpoints working
- [ ] Error logging configured
- [ ] Uptime monitoring set up (optional)
- [ ] Analytics configured (optional)

## 📊 Cost Verification

### Free Tier Limits
- [ ] Vercel: Within free tier limits
- [ ] Railway: Within free tier or budget approved
- [ ] MongoDB Atlas: Within free tier (512MB)
- [ ] Total monthly cost acceptable

## 🎯 Final Verification

### User Experience
- [ ] Website loads quickly
- [ ] All pages accessible
- [ ] Navigation works smoothly
- [ ] Forms submit correctly
- [ ] Error messages display properly
- [ ] Loading states show correctly

### AI Features
- [ ] Camera streaming works
- [ ] Person detection works
- [ ] Bounding boxes appear
- [ ] Tracking IDs work
- [ ] Zone breach alerts work
- [ ] Voice alerts work (if enabled)

### Database
- [ ] Data persists across sessions
- [ ] Logs are saved correctly
- [ ] Queries perform well
- [ ] No connection errors

## 🐛 Troubleshooting Ready

### Common Issues Prepared
- [ ] CORS error solution documented
- [ ] WebSocket connection fix documented
- [ ] MongoDB connection fix documented
- [ ] AI detection troubleshooting documented
- [ ] Performance optimization tips documented

## 📞 Support Ready

### Documentation Available
- [ ] `VERCEL_QUICK_START.md` - Step-by-step guide
- [ ] `VERCEL_DEPLOYMENT.md` - Detailed deployment guide
- [ ] `DEPLOYMENT.md` - Production deployment guide
- [ ] `QUICK_REFERENCE.md` - Quick reference card
- [ ] `README.md` - Project overview

### Contact Information
- [ ] Support email configured
- [ ] Issue tracker set up
- [ ] Documentation website (optional)

## ✅ Deployment Complete!

Once all checkboxes are marked, your deployment is complete and ready for production use!

**Next Steps:**
1. Monitor the application for any issues
2. Gather user feedback
3. Plan for scaling as needed
4. Set up regular backups
5. Schedule maintenance windows

---

**Deployment Date:** _______________
**Deployed By:** _______________
**Version:** _______________
