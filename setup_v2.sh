#!/bin/bash
# AI Agent Security Firewall v2.0 - Setup Script

echo "🚀 Starting AI Agent Security Firewall v2.0 Setup..."

# 1. Stop existing containers
docker-compose down

# 2. Build and start services
echo "📦 Building and starting containers..."
docker-compose up --build -d

# 3. Wait for DB to be ready
echo "⏳ Waiting for PostgreSQL to initialize..."
sleep 5

# 4. Success message
echo "✅ v2.0 Deployment Complete!"
echo "Backend: http://localhost:8000"
echo "Frontend: http://localhost:5173"
echo "API Docs: http://localhost:8000/docs"
echo "Default Credentials: admin / admin123"
