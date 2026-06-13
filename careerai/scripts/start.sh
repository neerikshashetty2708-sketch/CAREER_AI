#!/bin/bash
# CareerAI — Quick start script
set -e

echo "🚀 Starting CareerAI..."

# Check for .env
if [ ! -f backend/.env ]; then
  cp backend/.env.example backend/.env
  echo "⚠️  Created backend/.env — please add your ANTHROPIC_API_KEY"
fi
if [ ! -f frontend/.env ]; then
  cp frontend/.env.example frontend/.env
fi

MODE=${1:-local}

if [ "$MODE" = "docker" ]; then
  echo "🐳 Starting with Docker Compose..."
  docker compose up --build
else
  echo "📦 Installing backend dependencies..."
  cd backend
  python -m venv .venv 2>/dev/null || true
  source .venv/bin/activate
  pip install -q -r requirements.txt
  echo "✅ Backend dependencies installed"

  echo "📦 Installing frontend dependencies..."
  cd ../frontend
  npm install --silent
  echo "✅ Frontend dependencies installed"

  echo ""
  echo "════════════════════════════════════════"
  echo "  CareerAI is ready!"
  echo "  Backend:  http://localhost:8000"
  echo "  Frontend: http://localhost:3000"
  echo "  API Docs: http://localhost:8000/api/docs"
  echo "════════════════════════════════════════"
  echo ""

  # Start backend and frontend in parallel
  cd ../backend
  source .venv/bin/activate
  uvicorn main:app --reload --port 8000 &
  BACKEND_PID=$!

  cd ../frontend
  npm run dev &
  FRONTEND_PID=$!

  trap "kill $BACKEND_PID $FRONTEND_PID" EXIT
  wait
fi
