"""
Health check and status endpoints for monitoring.
"""
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.db import connection
from django.db.utils import OperationalError
import logging

logger = logging.getLogger(__name__)


@api_view(['GET'])
@permission_classes([AllowAny])
def health_check(request):
    """
    Health check endpoint to verify API is running.
    Useful for monitoring and load balancers.
    """
    try:
        # Test database connection
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        
        return Response(
            {
                "status": "healthy",
                "message": "API is running and database is accessible",
                "version": "1.0.0",
            }
        )
    except OperationalError as e:
        logger.error(f"Database connection error: {e}")
        return Response(
            {
                "status": "unhealthy",
                "message": "Database is not accessible",
                "error": str(e),
            },
            status=503
        )


@api_view(['GET'])
@permission_classes([AllowAny])
def api_info(request):
    """
    Get API information and available endpoints.
    """
    from django.conf import settings
    
    return Response(
        {
            "name": "URL Shortener API",
            "version": "1.0.0",
            "description": "A simple URL shortening service similar to Bitly",
            "documentation": f"http://{request.get_host()}/api/docs/",
            "endpoints": {
                "auth": {
                    "register": "POST /api/auth/register/",
                    "login": "POST /api/auth/login/",
                    "me": "GET /api/auth/me/",
                },
                "urls": {
                    "create": "POST /api/shorten/",
                    "list": "GET /api/my-urls/",
                    "details": "GET /api/url/{id}/",
                    "update": "PUT /api/url/{id}/",
                    "delete": "DELETE /api/url/{id}/",
                    "redirect": "GET /{code}/",
                },
                "analytics": {
                    "url_analytics": "GET /api/analytics/{code}/",
                    "summary": "GET /api/analytics/summary/",
                },
            },
            "environment": "development" if settings.DEBUG else "production",
            "database": settings.DATABASES["default"]["ENGINE"].split(".")[-1],
        }
    )
