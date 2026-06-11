from rest_framework import serializers
from .models import ShortenedURL


class ShortenedURLSerializer(serializers.ModelSerializer):
    """
    Serializer for creating and updating shortened URLs.
    """
    short_url = serializers.SerializerMethodField()
    is_expired = serializers.SerializerMethodField()
    
    class Meta:
        model = ShortenedURL
        fields = [
            'id',
            'original_url',
            'short_code',
            'custom_alias',
            'short_url',
            'click_count',
            'created_at',
            'expires_at',
            'is_active',
            'is_expired',
        ]
        read_only_fields = ['id', 'short_code', 'click_count', 'created_at', 'is_expired']
    
    def get_short_url(self, obj):
        return obj.short_url
    
    def get_is_expired(self, obj):
        return obj.is_expired
    
    def create(self, validated_data):
        """
        Create a new shortened URL.
        Auto-generates short_code if not provided.
        """
        from utils.short_code_generator import generate_short_code
        
        user = self.context['request'].user
        
        # Generate unique short code
        if not validated_data.get('custom_alias'):
            short_code = generate_short_code()
            while ShortenedURL.objects.filter(short_code=short_code).exists():
                short_code = generate_short_code()
            validated_data['short_code'] = short_code
        
        validated_data['user'] = user
        return super().create(validated_data)


class ShortenedURLUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating shortened URLs (e.g., expiry date)."""
    
    class Meta:
        model = ShortenedURL
        fields = ['expires_at', 'is_active']


class ShortenedURLListSerializer(serializers.ModelSerializer):
    """Serializer for listing shortened URLs."""
    short_url = serializers.SerializerMethodField()
    is_expired = serializers.SerializerMethodField()
    
    class Meta:
        model = ShortenedURL
        fields = [
            'id',
            'original_url',
            'short_code',
            'custom_alias',
            'short_url',
            'click_count',
            'created_at',
            'expires_at',
            'is_active',
            'is_expired',
        ]
    
    def get_short_url(self, obj):
        return obj.short_url
    
    def get_is_expired(self, obj):
        return obj.is_expired
