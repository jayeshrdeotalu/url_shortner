from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.db.models import Count
from django.utils import timezone
from datetime import timedelta

from apps.urls.models import ShortenedURL, URLClick
from .serializers import URLAnalyticsSerializer


class AnalyticsViewSet(viewsets.ViewSet):
    """
    ViewSet for URL analytics.
    
    Endpoints:
    - GET /api/analytics/<short_code>/: Get analytics for a specific URL
    - GET /api/analytics/summary/: Get summary analytics for all user's URLs
    """
    
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['get'], url_path='(?P<code>[^/.]+)', permission_classes=[IsAuthenticated])
    def get_analytics(self, request, code=None):
        """
        Get detailed analytics for a specific shortened URL.
        
        Response includes:
        - Total clicks
        - Clicks by date
        - Top referrers
        - Top user agents
        """
        shortened_url = get_object_or_404(
            ShortenedURL,
            models.Q(short_code=code) | models.Q(custom_alias=code),
            user=request.user
        )
        
        # Get analytics data
        clicks = URLClick.objects.filter(shortened_url=shortened_url)
        total_clicks = clicks.count()
        
        # Clicks by date (last 30 days)
        thirty_days_ago = timezone.now() - timedelta(days=30)
        clicks_by_date = clicks.filter(
            clicked_at__gte=thirty_days_ago
        ).extra(
            select={'date': 'DATE(clicked_at)'}
        ).values('date').annotate(count=Count('id')).order_by('date')
        
        # Top referrers
        top_referrers = clicks.values('referrer').annotate(
            count=Count('id')
        ).order_by('-count')[:10]
        
        # Top user agents
        top_user_agents = clicks.values('user_agent').annotate(
            count=Count('id')
        ).order_by('-count')[:10]
        
        data = {
            'short_code': shortened_url.short_code,
            'custom_alias': shortened_url.custom_alias,
            'original_url': shortened_url.original_url,
            'short_url': shortened_url.short_url,
            'total_clicks': total_clicks,
            'created_at': shortened_url.created_at,
            'expires_at': shortened_url.expires_at,
            'clicks_by_date': list(clicks_by_date),
            'top_referrers': list(top_referrers),
            'top_user_agents': list(top_user_agents),
        }
        
        return Response(data, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def summary(self, request):
        """
        Get summary analytics for all URLs created by the user.
        
        Response includes:
        - Total URLs
        - Total clicks across all URLs
        - Most clicked URL
        - Least clicked URL
        """
        user_urls = ShortenedURL.objects.filter(user=request.user)
        
        total_urls = user_urls.count()
        total_clicks = URLClick.objects.filter(
            shortened_url__in=user_urls
        ).count()
        
        # Most clicked URL
        most_clicked = user_urls.order_by('-click_count').first()
        most_clicked_data = None
        if most_clicked:
            most_clicked_data = {
                'short_code': most_clicked.short_code,
                'original_url': most_clicked.original_url,
                'clicks': most_clicked.click_count,
            }
        
        # Least clicked URL
        least_clicked = user_urls.order_by('click_count').first()
        least_clicked_data = None
        if least_clicked:
            least_clicked_data = {
                'short_code': least_clicked.short_code,
                'original_url': least_clicked.original_url,
                'clicks': least_clicked.click_count,
            }
        
        data = {
            'total_urls': total_urls,
            'total_clicks': total_clicks,
            'average_clicks_per_url': total_clicks / total_urls if total_urls > 0 else 0,
            'most_clicked_url': most_clicked_data,
            'least_clicked_url': least_clicked_data,
            'urls': URLAnalyticsSerializer(user_urls, many=True).data,
        }
        
        return Response(data, status=status.HTTP_200_OK)


# Import models.Q
from django.db import models
