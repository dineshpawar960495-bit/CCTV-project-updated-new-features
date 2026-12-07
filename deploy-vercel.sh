#!/bin/bash

# SENTINEL AI - Vercel Deployment Script
# This script helps deploy the frontend to Vercel

echo "🚀 SENTINEL AI - Vercel Deployment"
echo "=================================="
echo ""

# Check if vercel CLI is installed
if ! command -v vercel &> /dev/null; then
    echo "📦 Installing Vercel CLI..."
    npm i -g vercel
fi

# Navigate to Frontend directory
cd Frontend

echo "📁 Changed to Frontend directory"
echo ""

# Check if .env exists
echo "🔧 Checking environment configuration..."
if [ ! -f .env ]; then
    echo "⚠️  No .env file found. Creating from example..."
    cp .env.example .env
    echo "📝 Please edit Frontend/.env with your backend and AI engine URLs"
    echo ""
    echo "Required variables:"
    echo "  VITE_API_URL=https://your-backend-url.com"
    echo "  VITE_WS_URL=wss://your-ai-engine-url.com"
    echo "  VITE_APP_NAME=SENTINEL AI"
    echo ""
    read -p "Press Enter after editing .env file..."
fi

# Install dependencies if needed
if [ ! -d "node_modules" ]; then
    echo "📦 Installing dependencies..."
    npm install
fi

# Build the project
echo "🏗️  Building project..."
npm run build

if [ $? -ne 0 ]; then
    echo "❌ Build failed! Please check the errors above."
    exit 1
fi

echo "✅ Build successful!"
echo ""

# Deploy to Vercel
echo "🚀 Deploying to Vercel..."
echo ""
echo "You will be prompted to:"
echo "  1. Link to existing project or create new"
echo "  2. Set up project settings"
echo "  3. Deploy"
echo ""

vercel

echo ""
echo "🎉 Deployment complete!"
echo ""
echo "📝 Next steps:"
echo "  1. Add environment variables in Vercel Dashboard"
echo "  2. Deploy Backend to Railway/Render"
echo "  3. Deploy AI Engine to Railway/Render"
echo "  4. Set up MongoDB Atlas"
echo ""
echo "📖 See VERCEL_DEPLOYMENT.md for detailed instructions"
