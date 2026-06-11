from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ShortenedURLViewSet

router = DefaultRouter()
router.register('url', ShortenedURLViewSet, basename='url')

urlpatterns = [
    # URL shortening endpoints
    path('shorten/', ShortenedURLViewSet.as_view({'post': 'shorten'}), name='shorten'),
    path('my-urls/', ShortenedURLViewSet.as_view({'get': 'my_urls'}), name='my-urls'),
    path('', include(router.urls)),
]
