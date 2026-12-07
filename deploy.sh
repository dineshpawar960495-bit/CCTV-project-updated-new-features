#!/bin/bash

# SENTINEL AI - Production Deployment Script
# This script sets up the entire stack for production deployment

set -e

echo "🚀 Starting SENTINEL AI Production Deployment..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file from example..."
    cp .env.production.example .env
    echo "⚠️  Please edit .env file with your production values before continuing."
    echo "   Required: MONGO_PASSWORD, JWT_SECRET, DOMAIN"
    exit 1
fi

# Pull latest images
echo "📥 Pulling latest Docker images..."
docker-compose pull

# Build and start services
echo "🏗️  Building and starting services..."
docker-compose up -d --build

# Wait for services to be healthy
echo "⏳ Waiting for services to be healthy..."
sleep 30

# Check service status
echo "📊 Checking service status..."
docker-compose ps

# Run health checks
echo "🏥 Running health checks..."

# Backend health check
if curl -f http://localhost:5000/health > /dev/null 2>&1; then
    echo "✅ Backend is healthy"
else
    echo "❌ Backend health check failed"
fi

# AI Engine health check
if curl -f http://localhost:8000/health > /dev/null 2>&1; then
    echo "✅ AI Engine is healthy"
else
    echo "❌ AI Engine health check failed"
fi

# Frontend health check
if curl -f http://localhost/ > /dev/null 2>&1; then
    echo "✅ Frontend is healthy"
else
    echo "❌ Frontend health check failed"
fi

echo ""
echo "🎉 Deployment complete!"
echo ""
echo "📋 Service URLs:"
echo "   Frontend: http://localhost"
echo "   Backend API: http://localhost:5000"
echo "   AI Engine: http://localhost:8000"
echo "   MongoDB: localhost:27017"
echo ""
echo "📊 View logs: docker-compose logs -f"
echo "🛑 Stop services: docker-compose down"
echo ""
echo "⚠️  Don't forget to:"
echo "   1. Update .env with your production values"
echo "   2. Configure your domain and SSL certificates"
echo "   3. Set up a reverse proxy (nginx/traefik) for production"
echo "   4. Configure firewall rules"
echo "   5. Set up monitoring and backups"
