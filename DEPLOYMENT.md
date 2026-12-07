# SENTINEL AI - Production Deployment Guide

## Overview

SENTINEL AI is a full-stack surveillance system with:
- **Frontend**: React + Vite (port 80)
- **Backend**: Node.js + Express (port 5000)
- **AI Engine**: Python + FastAPI + YOLOv8 (port 8000)
- **Database**: MongoDB (port 27017)

## Prerequisites

- Docker and Docker Compose installed
- At least 8GB RAM (16GB recommended for AI workloads)
- GPU recommended for AI inference (optional)
- Domain name for production deployment
- SSL certificate (Let's Encrypt recommended)

## Quick Start (Development)

### 1. Clone the repository
```bash
git clone <repository-url>
cd sentinel-ai
```

### 2. Set up environment variables
```bash
# For development
cp .env.production.example .env
# Edit .env with your values
```

### 3. Start all services
```bash
# Using Docker Compose
docker-compose up -d

# Or using the deployment script
chmod +x deploy.sh
./deploy.sh
```

### 4. Access the application
- Frontend: http://localhost
- Backend API: http://localhost:5000
- AI Engine: http://localhost:8000

## Production Deployment

### 1. Server Requirements

**Minimum:**
- CPU: 4 cores
- RAM: 8GB
- Storage: 50GB SSD
- OS: Ubuntu 20.04+ or similar

**Recommended:**
- CPU: 8+ cores
- RAM: 16GB+
- GPU: NVIDIA RTX 3060+ (for AI acceleration)
- Storage: 100GB+ SSD

### 2. Domain Setup

1. Point your domain to your server IP
2. Update `.env` file:
```bash
DOMAIN=yourdomain.com
SSL_EMAIL=admin@yourdomain.com
```

### 3. SSL Certificate Setup

Using Let's Encrypt:
```bash
# Install certbot
sudo apt-get install certbot python3-certbot-nginx

# Get certificate
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com

# Auto-renewal
sudo certbot renew --dry-run
```

### 4. Reverse Proxy Configuration

Create `/etc/nginx/sites-available/sentinel-ai`:
```nginx
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    # Frontend
    location / {
        proxy_pass http://localhost:80;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Backend API
    location /api {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # WebSocket (AI Engine)
    location /ws {
        proxy_pass http://localhost:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 86400;
    }
}
```

Enable the site:
```bash
sudo ln -s /etc/nginx/sites-available/sentinel-ai /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### 5. Firewall Configuration

```bash
# Allow HTTP and HTTPS
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp

# Allow SSH
sudo ufw allow 22/tcp

# Enable firewall
sudo ufw enable
```

### 6. Start Services

```bash
# Start all services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f
```

## Configuration

### Environment Variables

Edit `.env` file with your production values:

```bash
# Database
MONGO_PASSWORD=your_secure_password
JWT_SECRET=your_super_secret_jwt_key

# Domain
DOMAIN=yourdomain.com
SSL_EMAIL=admin@yourdomain.com

# AI Engine
DEVICE=auto  # or 'cuda' for GPU, 'cpu' for CPU-only
FRAME_RATE=30
JPEG_QUALITY=75
```

### Camera Configuration

1. Access the frontend at https://yourdomain.com
2. Navigate to Hardware Management
3. Add your IP cameras with RTSP/MJPEG URLs
4. Cameras will automatically connect to the AI engine

## Monitoring & Maintenance

### Health Checks

All services include health checks:
- Backend: `http://localhost:5000/health`
- AI Engine: `http://localhost:8000/health`
- Frontend: `http://localhost/`

### Logs

```bash
# View all logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f backend
docker-compose logs -f ai_engine
docker-compose logs -f frontend
```

### Backup

```bash
# Backup MongoDB
docker-compose exec mongodb mongodump --out /data/backup

# Restore MongoDB
docker-compose exec mongodb mongorestore /data/backup
```

### Updates

```bash
# Pull latest code
git pull

# Rebuild and restart
docker-compose down
docker-compose up -d --build
```

## Troubleshooting

### Camera not connecting

1. Check AI Engine logs: `docker-compose logs -f ai_engine`
2. Verify camera URL is accessible from the server
3. Check WebSocket connection in browser console
4. Ensure firewall allows WebSocket connections

### AI detection not working

1. Check if model file exists: `yolov8s.pt`
2. Verify GPU drivers if using CUDA
3. Check AI Engine logs for inference errors
4. Adjust confidence threshold in `.env`

### Performance issues

1. Reduce `FRAME_RATE` in `.env`
2. Increase `INFERENCE_RESOLUTION` for better quality
3. Use GPU for AI inference
4. Scale horizontally with load balancer

## Security Checklist

- [ ] Change default passwords in `.env`
- [ ] Use strong JWT_SECRET
- [ ] Enable HTTPS with valid SSL certificate
- [ ] Configure firewall rules
- [ ] Set up regular backups
- [ ] Monitor logs for suspicious activity
- [ ] Keep Docker images updated
- [ ] Use environment variables for secrets
- [ ] Disable debug mode in production
- [ ] Set up rate limiting on API endpoints

## Scaling

For high-traffic deployments:

1. **Load Balancer**: Use Nginx or HAProxy
2. **Multiple AI Engines**: Scale AI Engine horizontally
3. **Database**: Use MongoDB replica set
4. **CDN**: Serve static assets from CDN
5. **Monitoring**: Set up Prometheus + Grafana

## Support

For issues and questions:
- Check logs: `docker-compose logs -f`
- Review documentation
- Contact support team
