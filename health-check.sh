#!/bin/bash

# SENTINEL AI - Health Check Script
# Tests all services to ensure they're running

echo "🏥 SENTINEL AI - Health Check"
echo "============================="
echo ""

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to check HTTP endpoint
check_endpoint() {
    local name=$1
    local url=$2
    local expected=$3

    echo -n "Checking $name... "

    if curl -s -f "$url" > /dev/null 2>&1; then
        echo -e "${GREEN}✓ Healthy${NC}"
        return 0
    else
        echo -e "${RED}✗ Failed${NC}"
        return 1
    fi
}

# Check Backend
check_endpoint "Backend API" "http://localhost:5000/health"

# Check AI Engine
check_endpoint "AI Engine" "http://localhost:8000/health"

# Check Frontend
check_endpoint "Frontend" "http://localhost:5173"

# Check MongoDB (if running locally)
echo -n "Checking MongoDB... "
if command -v mongosh &> /dev/null; then
    if mongosh --eval "db.adminCommand('ping')" > /dev/null 2>&1; then
        echo -e "${GREEN}✓ Connected${NC}"
    else
        echo -e "${YELLOW}⚠ Not running (optional for development)${NC}"
    fi
else
    echo -e "${YELLOW}⚠ mongosh not installed${NC}"
fi

echo ""
echo "📊 Service Status Summary:"
echo "=========================="

# Check if services are running
backend_running=$(curl -s http://localhost:5000/health > /dev/null 2>&1 && echo "yes" || echo "no")
ai_running=$(curl -s http://localhost:8000/health > /dev/null 2>&1 && echo "yes" || echo "no")
frontend_running=$(curl -s http://localhost:5173 > /dev/null 2>&1 && echo "yes" || echo "no")

echo "Backend: $([ "$backend_running" = "yes" ] && echo -e "${GREEN}Running${NC}" || echo -e "${RED}Stopped${NC}")"
echo "AI Engine: $([ "$ai_running" = "yes" ] && echo -e "${GREEN}Running${NC}" || echo -e "${RED}Stopped${NC}")"
echo "Frontend: $([ "$frontend_running" = "yes" ] && echo -e "${GREEN}Running${NC}" || echo -e "${RED}Stopped${NC}")"

echo ""
if [ "$backend_running" = "yes" ] && [ "$ai_running" = "yes" ] && [ "$frontend_running" = "yes" ]; then
    echo -e "${GREEN}🎉 All services are running!${NC}"
    echo ""
    echo "🌐 Access points:"
    echo "  Frontend: http://localhost:5173"
    echo "  Backend: http://localhost:5000"
    echo "  AI Engine: http://localhost:8000"
else
    echo -e "${YELLOW}⚠ Some services are not running${NC}"
    echo ""
    echo "To start services:"
    echo "  Backend: cd Backend && npm start"
    echo "  AI Engine: cd AI_Engine && python main.py"
    echo "  Frontend: cd Frontend && npm run dev"
fi
