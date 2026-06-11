from rest_framework import serializers
from apps.urls.models import ShortenedURL


class URLAnalyticsSerializer(serializers.ModelSerializer):
    """Serializer for URL analytics."""
    short_url = serializers.SerializerMethodField()
    
    class Meta:
        model = ShortenedURL
        fields = [
            'id',
            'short_code',
            'custom_alias',
            'original_url',
            'short_url',
            'click_count',
            'created_at',
        ]
    
    def get_short_url(self, obj):
        return obj.short_url
