#!/bin/bash
# Quick setup script for Docker

echo "🚀 Starting URL Shortener API with Docker..."

# Check if docker-compose is available
if ! command -v docker-compose &> /dev/null; then
    echo "❌ docker-compose is not installed. Please install Docker Desktop or docker-compose."
    exit 1
fi

# Build and start containers
echo "📦 Building Docker images..."
docker-compose build

echo "🐳 Starting containers..."
docker-compose up -d

# Wait for services to be ready
echo "⏳ Waiting for services to be ready..."
sleep 5

# Run migrations
echo "🗄️  Running database migrations..."
docker-compose exec -T web python manage.py migrate

# Create superuser
echo "👤 Creating superuser..."
echo "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.create_superuser('admin', 'admin@example.com', 'admin')" | docker-compose exec -T web python manage.py shell

# Collect static files
echo "📁 Collecting static files..."
docker-compose exec -T web python manage.py collectstatic --noinput

echo ""
echo "✨ Setup complete!"
echo ""
echo "Services running:"
echo "- API: http://localhost:8000"
echo "- API Docs: http://localhost:8000/api/docs/"
echo "- Admin: http://localhost:8000/admin/"
echo "- PostgreSQL: localhost:5432"
echo "- Redis: localhost:6379"
echo ""
echo "Default admin credentials:"
echo "- Username: admin"
echo "- Password: admin"
echo ""
echo "View logs: docker-compose logs -f web"
echo "Stop services: docker-compose down"
