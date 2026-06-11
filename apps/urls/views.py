from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.http import HttpResponsePermanentRedirect
from django.db import models
import logging

from .models import ShortenedURL, URLClick
from .serializers import (
    ShortenedURLSerializer,
    ShortenedURLUpdateSerializer,
    ShortenedURLListSerializer,
)
from utils.validators import validate_url

logger = logging.getLogger(__name__)


def _get_client_ip(request):
    """Get the client's IP address from the request."""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


@api_view(['GET'])
@permission_classes([AllowAny])
def redirect_to_url(request, code):
    """
    Redirect to the original URL based on short code or custom alias.
    Increments click count and tracks the click.
    
    Parameters:
    - code: Short code or custom alias
    """
    # Try to find by custom alias first, then by short code
    shortened_url = ShortenedURL.objects.filter(
        models.Q(custom_alias=code) | models.Q(short_code=code)
    ).first()
    
    if not shortened_url:
        return Response(
            {"error": "Short URL not found"},
            status=status.HTTP_404_NOT_FOUND
        )
    
    # Check if URL is active
    if not shortened_url.is_active:
        return Response(
            {"error": "This URL has been deactivated"},
            status=status.HTTP_410_GONE
        )
    
    # Check if URL has expired
    if shortened_url.is_expired:
        return Response(
            {"error": "This URL has expired"},
            status=status.HTTP_410_GONE
        )
    
    # Increment click count
    shortened_url.increment_click_count()
    
    # Track the click
    URLClick.objects.create(
        shortened_url=shortened_url,
        user_agent=request.META.get('HTTP_USER_AGENT', ''),
        ip_address=_get_client_ip(request),
        referrer=request.META.get('HTTP_REFERER'),
    )
    
    logger.info(f"Redirect: {code} -> {shortened_url.original_url}")
    
    # Return redirect response
    return HttpResponsePermanentRedirect(shortened_url.original_url)


class ShortenedURLViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing shortened URLs.
    
    Endpoints:
    - POST /api/shorten/: Create a new shortened URL
    - GET /api/my-urls/: List all URLs created by the user
    - GET /api/url/<id>/: Get details of a specific URL
    - PUT /api/url/<id>/: Update a URL (expiry date, active status)
    - DELETE /api/url/<id>/: Delete a shortened URL
    - GET /api/<short_code>/: Redirect to the original URL
    """
    
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Return only URLs created by the current user."""
        return ShortenedURL.objects.filter(user=self.request.user)
    
    def get_serializer_class(self):
        """Use different serializers for different actions."""
        if self.action == 'list':
            return ShortenedURLListSerializer
        elif self.action in ['update', 'partial_update']:
            return ShortenedURLUpdateSerializer
        return ShortenedURLSerializer
    
    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def shorten(self, request):
        """
        Create a shortened URL.
        
        Expected request body:
        {
            "original_url": "https://example.com/very/long/url",
            "custom_alias": "myalias",  # Optional
            "expires_at": "2024-12-31T23:59:59Z"  # Optional
        }
        """
        serializer = ShortenedURLSerializer(data=request.data, context={'request': request})
        
        # Validate URL
        original_url = request.data.get('original_url')
        if not validate_url(original_url):
            return Response(
                {"error": "Invalid URL format"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if serializer.is_valid():
            shortened_url = serializer.save()
            logger.info(f"User {request.user.id} created shortened URL: {shortened_url.short_code}")
            return Response(
                {
                    "message": "URL shortened successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my_urls(self, request):
        """
        List all shortened URLs created by the current user.
        Supports pagination.
        """
        queryset = self.get_queryset()
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = ShortenedURLListSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = ShortenedURLListSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def destroy(self, request, *args, **kwargs):
        """Delete a shortened URL."""
        instance = self.get_object()
        logger.info(f"User {request.user.id} deleted URL: {instance.short_code}")
        self.perform_destroy(instance)
        return Response(
            {"message": "URL deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )
    
    def update(self, request, *args, **kwargs):
        """Update a shortened URL (e.g., change expiry date)."""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        logger.info(f"User {request.user.id} updated URL: {instance.short_code}")
        return Response(serializer.data, status=status.HTTP_200_OK)

