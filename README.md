# URL Shortener API

A professional, scalable URL shortening service built with Django REST Framework. Similar to Bitly, this backend API allows users to create short URLs, track analytics, and manage their shortened links.

## 🎯 Features

### Core Features
- **URL Shortening**: Convert long URLs into short, shareable links
- **Custom Aliases**: Create custom short codes for URLs
- **URL Expiry**: Set expiration dates for shortened URLs
- **Click Tracking**: Track the number of clicks for each shortened URL
- **Analytics**: Detailed analytics including referrers and user agents
- **User Management**: User registration and JWT authentication

### Technical Features
- **JWT Authentication**: Secure token-based authentication
- **RESTful API**: Clean, professional API design
- **PostgreSQL**: Robust relational database
- **Redis**: Optional caching layer (included in Docker)
- **Docker Support**: Complete containerization with docker-compose
- **API Documentation**: Swagger/OpenAPI documentation at `/api/docs/`
- **Pagination**: Built-in pagination for list endpoints
- **CORS Support**: Cross-origin resource sharing configured

## 📋 Project Structure

```
url_shortener/
├── core/                    # Django project settings
│   ├── settings.py         # Main settings file
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py            # WSGI application
├── apps/                    # Django applications
│   ├── auth/              # User authentication
│   │   ├── models.py      # User model
│   │   ├── serializers.py # User serializers
│   │   ├── views.py       # Auth views
│   │   └── urls.py        # Auth URLs
│   ├── urls/              # URL shortening
│   │   ├── models.py      # ShortenedURL models
│   │   ├── serializers.py # URL serializers
│   │   ├── views.py       # URL views
│   │   └── urls.py        # URL routing
│   └── analytics/         # Analytics and reporting
│       ├── views.py       # Analytics views
│       ├── serializers.py # Analytics serializers
│       └── urls.py        # Analytics URLs
├── utils/                   # Utility functions
│   ├── validators.py      # URL validation
│   └── short_code_generator.py  # Code generation
├── services/              # Business logic services
├── manage.py              # Django management
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── Dockerfile            # Docker configuration
└── docker-compose.yml    # Docker Compose configuration
```

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- PostgreSQL 13+ (or Docker)
- Redis (optional, or Docker)
- pip or conda

### Local Development Setup

1. **Clone the repository**
```bash
cd /home/jay/Desktop/ws/url_shortner
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env file with your configuration
```

5. **Database setup**
```bash
# Run migrations
python manage.py migrate

# Create a superuser for admin access
python manage.py createsuperuser
```

6. **Run the development server**
```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000`

### Docker Setup (Recommended)

1. **Build and run with Docker Compose**
```bash
docker-compose up -d
```

2. **Run migrations inside the container**
```bash
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser
```

3. **Access the application**
- API: `http://localhost:8000`
- API Docs: `http://localhost:8000/api/docs/`
- Admin Panel: `http://localhost:8000/admin/`

## 📚 API Endpoints

### Authentication

#### Register User
```http
POST /api/auth/register/
Content-Type: application/json

{
    "email": "user@example.com",
    "username": "username",
    "password": "securepassword123",
    "password2": "securepassword123"
}
```

**Response:**
```json
{
    "message": "User registered successfully",
    "user": {
        "id": 1,
        "email": "user@example.com",
        "username": "username",
        "created_at": "2024-01-15T10:30:00Z"
    }
}
```

#### Login
```http
POST /api/auth/login/
Content-Type: application/json

{
    "email": "user@example.com",
    "password": "securepassword123"
}
```

**Response:**
```json
{
    "message": "Login successful",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "user": {
        "id": 1,
        "email": "user@example.com",
        "username": "username",
        "created_at": "2024-01-15T10:30:00Z"
    }
}
```

#### Get Current User
```http
GET /api/auth/me/
Authorization: Bearer {access_token}
```

### URL Shortening

#### Create Short URL
```http
POST /api/shorten/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "original_url": "https://example.com/very/long/url/path",
    "custom_alias": "myalias",        # Optional
    "expires_at": "2024-12-31T23:59:59Z"  # Optional
}
```

**Response:**
```json
{
    "message": "URL shortened successfully",http://localhost:8000/api/docs/
    "data": {
        "id": 1,
        "original_url": "https://example.com/very/long/url/path",
        "short_code": "aBc1D2e",
        "custom_alias": "myalias",
        "short_url": "http://localhost:8000/api/myalias/",
        "click_count": 0,
        "created_at": "2024-01-15T10:30:00Z",
        "expires_at": "2024-12-31T23:59:59Z",
        "is_active": true,
        "is_expired": false
    }
}
```

#### List User's URLs
```http
GET /api/my-urls/
Authorization: Bearer {access_token}
```

**Response:**
```json
{
    "count": 25,
    "next": "http://localhost:8000/api/my-urls/?page=2",
    "previous": null,
    "results": [
        {
            "id": 1,
            "original_url": "https://example.com/url",
            "short_code": "aBc1D2e",
            "custom_alias": "myalias",
            "short_url": "http://localhost:8000/api/myalias/",
            "click_count": 42,
            "created_at": "2024-01-15T10:30:00Z",
            "expires_at": null,
            "is_active": true,
            "is_expired": false
        }
    ]
}
```

#### Get URL Details
```http
GET /api/url/{id}/
Authorization: Bearer {access_token}
```

#### Update URL (Expiry, Status)
```http
PUT /api/url/{id}/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "expires_at": "2025-12-31T23:59:59Z",
    "is_active": true
}
```

#### Delete URL
```http
DELETE /api/url/{id}/
Authorization: Bearer {access_token}
```

#### Redirect to Original URL
```http
GET /api/{short_code}/
# Redirects to original URL and increments click count
```

### Analytics

#### Get URL Analytics
```http
GET /api/analytics/{short_code}/
Authorization: Bearer {access_token}
```

**Response:**
```json
{
    "short_code": "aBc1D2e",
    "custom_alias": "myalias",
    "original_url": "https://example.com/url",
    "short_url": "http://localhost:8000/api/myalias/",
    "total_clicks": 42,
    "created_at": "2024-01-15T10:30:00Z",
    "expires_at": null,
    "clicks_by_date": [
        {
            "date": "2024-01-15",
            "count": 5
        }
    ],
    "top_referrers": [
        {
            "referrer": "https://twitter.com",
            "count": 15
        }
    ],
    "top_user_agents": [
        {
            "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)...",
            "count": 8
        }
    ]
}
```

#### Get Analytics Summary
```http
GET /api/analytics/summary/
Authorization: Bearer {access_token}
```

**Response:**
```json
{
    "total_urls": 25,
    "total_clicks": 542,
    "average_clicks_per_url": 21.68,
    "most_clicked_url": {
        "short_code": "xyz789",
        "original_url": "https://example.com/popular",
        "clicks": 95
    },
    "least_clicked_url": {
        "short_code": "abc123",
        "original_url": "https://example.com/unpopular",
        "clicks": 1
    },
    "urls": [
        {
            "id": 1,
            "short_code": "aBc1D2e",
            "custom_alias": "myalias",
            "original_url": "https://example.com/url",
            "short_url": "http://localhost:8000/api/myalias/",
            "click_count": 42,
            "created_at": "2024-01-15T10:30:00Z"
        }
    ]
}
```

## 🔐 Authentication

The API uses JWT (JSON Web Tokens) for authentication. 

### How to use:
1. Register or login to get tokens
2. Include the access token in request headers:
```
Authorization: Bearer {access_token}
```

### Token Refresh:
To refresh your access token using the refresh token:
```http
POST /api/token/refresh/
Content-Type: application/json

{
    "refresh": "{refresh_token}"
}
```

## 🗄️ Database Schema

### User Model
- id (Primary Key)
- email (Unique)
- username (Unique)
- password
- created_at
- updated_at

### ShortenedURL Model
- id (Primary Key)
- user (Foreign Key → User)
- original_url
- short_code (Unique, Indexed)
- custom_alias (Unique, Indexed)
- click_count
- created_at (Indexed)
- expires_at
- is_active

### URLClick Model
- id (Primary Key)
- shortened_url (Foreign Key → ShortenedURL)
- user_agent
- ip_address
- referrer
- clicked_at (Indexed)

## 🛠️ Configuration

### Environment Variables
Create a `.env` file based on `.env.example`:

```
# Django Settings
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

# Database Configuration
DB_ENGINE=django.db.backends.postgresql
DB_NAME=url_shortener
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432

# Redis Configuration (Optional)
REDIS_URL=redis://localhost:6379/0

# JWT Settings
JWT_SECRET_KEY=your-jwt-secret-key
JWT_ALGORITHM=HS256

# CORS Settings
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000

# API Settings
DOMAIN_NAME=localhost:8000
```

## 📖 API Documentation

Interactive API documentation is available at:
- **Swagger UI**: `http://localhost:8000/api/docs/`
- **OpenAPI Schema**: `http://localhost:8000/api/schema/`

## 🧪 Testing

Run tests with:
```bash
python manage.py test
```

## 📊 Admin Panel

Access the Django admin panel at `http://localhost:8000/admin/` with your superuser credentials to:
- Manage users
- View and modify shortened URLs
- Monitor click analytics
- Manage URL expiry

## 🐳 Docker Commands

```bash
# Build images
docker-compose build

# Start services
docker-compose up -d

# View logs
docker-compose logs -f web

# Run migrations
docker-compose exec web python manage.py migrate

# Create superuser
docker-compose exec web python manage.py createsuperuser

# Stop services
docker-compose down

# Remove all data
docker-compose down -v
```

## 📈 Performance Features

- **Database Indexes**: Added on frequently queried fields (short_code, custom_alias, user, created_at)
- **Pagination**: Implemented for list endpoints (default 10 items per page)
- **Filtering & Sorting**: Available on all list endpoints
- **Redis Support**: Optional caching for frequently accessed URLs
- **Efficient Queries**: Select_related and prefetch_related used where appropriate

## 🔒 Security Features

- **JWT Authentication**: Secure token-based authentication
- **CORS Configuration**: Restricted cross-origin requests
- **Environment Variables**: Sensitive data in .env files
- **SQL Injection Prevention**: Django ORM prevents SQL injection
- **CSRF Protection**: Enabled by default
- **Password Hashing**: Django's PBKDF2 algorithm

## 📝 Development Best Practices

- **Clean Code**: Modular, readable code with comments
- **DRY Principle**: Reusable serializers and validators
- **Error Handling**: Proper HTTP status codes and error messages
- **Logging**: Configured logging for debugging
- **Type Hints**: Used where applicable for clarity

## 🤝 Contributing

1. Create a new branch for your feature
2. Write clean, commented code
3. Test your changes
4. Submit a pull request

## 📜 License

This project is licensed under the MIT License.

