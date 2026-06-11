# Development Guide

## Project Architecture

The project follows a modular architecture pattern:

```
url_shortener/
├── core/              # Django project configuration
├── apps/              # Feature apps
│   ├── auth/         # Authentication app
│   ├── urls/         # URL shortening app
│   └── analytics/    # Analytics app
├── utils/            # Shared utilities
├── services/         # Business logic services
└── manage.py         # Django management script
```

## Code Organization

### Apps Structure

Each app follows this structure:
- `models.py` - Database models
- `serializers.py` - DRF serializers for API
- `views.py` - API views
- `urls.py` - URL routing
- `admin.py` - Django admin configuration
- `apps.py` - App configuration

### Key Principles

1. **Separation of Concerns**: Each app handles a specific domain
2. **DRY (Don't Repeat Yourself)**: Reusable serializers, validators, and utilities
3. **Clean Code**: Clear naming, comments where needed
4. **Error Handling**: Proper HTTP status codes and error messages
5. **Security**: Django ORM prevents injection, CORS configured

## Development Workflow

### 1. Set Up Development Environment

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up .env file
cp .env.example .env

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Start development server
python manage.py runserver
```

### 2. Making Changes

#### Adding a New Feature

1. **Create a new app** (if needed):
```bash
python manage.py startapp feature_name
```

2. **Define models** in `apps/feature_name/models.py`:
```python
from django.db import models

class FeatureModel(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        indexes = [models.Index(fields=['created_at'])]
```

3. **Create serializers** in `apps/feature_name/serializers.py`:
```python
from rest_framework import serializers
from .models import FeatureModel

class FeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeatureModel
        fields = '__all__'
```

4. **Create views** in `apps/feature_name/views.py`:
```python
from rest_framework import viewsets
from .models import FeatureModel
from .serializers import FeatureSerializer

class FeatureViewSet(viewsets.ModelViewSet):
    queryset = FeatureModel.objects.all()
    serializer_class = FeatureSerializer
```

5. **Add URLs** in `apps/feature_name/urls.py`:
```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FeatureViewSet

router = DefaultRouter()
router.register('features', FeatureViewSet)

urlpatterns = [path('', include(router.urls))]
```

6. **Register in admin** in `apps/feature_name/admin.py`:
```python
from django.contrib import admin
from .models import FeatureModel

@admin.register(FeatureModel)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
```

7. **Add to INSTALLED_APPS** in `core/settings.py`:
```python
INSTALLED_APPS = [
    # ...
    'apps.feature_name',
]
```

8. **Create and run migrations**:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Database Migrations

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Show migration status
python manage.py showmigrations

# Revert to previous migration
python manage.py migrate app_name 0001
```

### 4. Testing

```bash
# Run all tests
python manage.py test

# Run tests for a specific app
python manage.py test apps.auth

# Run with verbose output
python manage.py test --verbosity=2

# Run with coverage (if coverage package installed)
coverage run --source='.' manage.py test
coverage report
```

### 5. Admin Panel

Access at `http://localhost:8000/admin/`

- Create test data easily
- Manage users and URLs
- Monitor analytics
- Handle permissions

## Common Tasks

### Creating Test Data

```bash
python manage.py shell

from django.contrib.auth.models import User
from apps.urls.models import ShortenedURL

# Create a user
user = User.objects.create_user('testuser', 'test@example.com', 'password123')

# Create shortened URLs
ShortenedURL.objects.create(
    user=user,
    original_url='https://example.com/test',
    short_code='test123'
)
```

### Database Queries in Shell

```bash
python manage.py shell

from apps.urls.models import ShortenedURL
from django.db.models import Q

# Get all URLs for a user
urls = ShortenedURL.objects.filter(user__id=1)

# Get most clicked URLs
top_urls = ShortenedURL.objects.order_by('-click_count')[:10]

# Count clicks
total_clicks = ShortenedURL.objects.values('user').annotate(
    total=Count('click_count')
)

# Filter by custom alias
alias_url = ShortenedURL.objects.get(custom_alias='myalias')
```

### Running Management Commands

```bash
# Create a custom management command
python manage.py startapp management/commands/my_command.py

# Run it
python manage.py my_command
```

## Performance Optimization

### Database Indexes

Already added for:
- `short_code` - frequent lookups during redirects
- `custom_alias` - unique constraint and lookups
- `user_id` - filtering by owner
- `created_at` - time-based queries

### Query Optimization

Use `select_related()` for ForeignKey:
```python
urls = ShortenedURL.objects.select_related('user').all()
```

Use `prefetch_related()` for reverse ForeignKey:
```python
users = User.objects.prefetch_related('shortened_urls').all()
```

### Caching

Redis is configured for future caching:
```python
from django.core.cache import cache

# Set cache
cache.set('key', 'value', timeout=3600)

# Get from cache
value = cache.get('key')

# Delete from cache
cache.delete('key')
```

## API Versioning (Future)

When adding new features, consider:
```python
# apps/urls/views.py
class ShortenedURLViewSet(viewsets.ModelViewSet):
    def get_serializer_class(self):
        if self.request.version == '1.0':
            return ShortenedURLSerializerV1
        return ShortenedURLSerializer
```

## Error Handling

Return proper error responses:
```python
from rest_framework import status
from rest_framework.response import Response

if not condition:
    return Response(
        {"error": "Descriptive error message"},
        status=status.HTTP_400_BAD_REQUEST
    )
```

## Logging

Configured in `core/settings.py`:
```python
import logging

logger = logging.getLogger(__name__)

logger.info("User created URL")
logger.warning("Rate limit approaching")
logger.error("Database connection failed")
```

View logs:
```bash
# File logs
tail -f logs/debug.log

# Console logs (during runserver)
# Visible in terminal output
```

## Security Checklist

Before deploying:
- [ ] Change `SECRET_KEY` in .env
- [ ] Set `DEBUG = False` in production
- [ ] Update `ALLOWED_HOSTS`
- [ ] Configure HTTPS
- [ ] Use strong passwords
- [ ] Enable CSRF protection
- [ ] Validate all user inputs
- [ ] Use environment variables for sensitive data
- [ ] Set up proper CORS origins
- [ ] Configure JWT expiration appropriately

## Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [SimpleJWT](https://django-rest-framework-simplejwt.readthedocs.io/)
- [drf-spectacular](https://drf-spectacular.readthedocs.io/)

## Troubleshooting

### Migration Issues
```bash
# Reset migrations (development only!)
python manage.py migrate apps.urls zero
python manage.py migrate
```

### Database Connection Issues
```bash
# Check database credentials in .env
# Ensure PostgreSQL is running

# For Docker
docker-compose logs db
```

### Import Errors
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Port Already in Use
```bash
# Run on different port
python manage.py runserver 8001
```

## Best Practices

1. **Always use transactions for critical operations**:
```python
from django.db import transaction

@transaction.atomic
def critical_operation():
    # Database operations
    pass
```

2. **Use Django signals for side effects**:
```python
from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=ShortenedURL)
def increment_user_stats(sender, instance, created, **kwargs):
    if created:
        # Update user statistics
        pass
```

3. **Write docstrings for views**:
```python
def my_view(request):
    """
    Get user's shortened URLs.
    
    Returns:
        List of shortened URLs created by the user.
    """
```

4. **Use constants for magic numbers**:
```python
# In settings or constants file
SHORT_CODE_LENGTH = 7
MAX_URLS_PER_USER = 1000
URL_EXPIRY_DAYS = 365
```

## Contributing

When contributing:
1. Follow PEP 8 style guide
2. Write tests for new features
3. Update documentation
4. Use meaningful commit messages
5. Keep functions small and focused
