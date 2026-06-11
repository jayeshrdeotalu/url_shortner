"""
Main URL Configuration
"""
from django.contrib import admin
from django.urls import path, include, re_path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from apps.urls.views import redirect_to_url
from apps.urls.health import health_check, api_info

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Health check endpoints
    path('health/', health_check, name='health-check'),
    path('api/info/', api_info, name='api-info'),
    
    # API Documentation
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    
    # API Endpoints
    path('api/auth/', include('apps.auth.urls')),
    path('api/', include('apps.urls.urls')),
    path('api/', include('apps.analytics.urls')),
    
    # Redirect endpoint for short codes (global level)
    re_path(r'^(?P<code>[a-zA-Z0-9_-]+)/$', redirect_to_url, name='global-redirect'),
]
