from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
import logging

User = get_user_model()
logger = logging.getLogger(__name__)


class ShortenedURL(models.Model):
    """
    Model to store shortened URLs with analytics.
    
    Fields:
    - user: Foreign key to User (who created the URL)
    - original_url: The long URL to shorten
    - short_code: Unique short code for the URL
    - custom_alias: Optional custom alias instead of generated code
    - click_count: Number of times the short URL was accessed
    - created_at: When the URL was created
    - expires_at: Optional expiration date
    - is_active: Whether the URL is still active
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='shortened_urls')
    original_url = models.URLField(max_length=2048)
    short_code = models.CharField(max_length=20, unique=True, db_index=True)
    custom_alias = models.CharField(max_length=20, unique=True, null=True, blank=True, db_index=True)
    click_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['short_code']),
            models.Index(fields=['custom_alias']),
            models.Index(fields=['user', 'created_at']),
        ]
        unique_together = [['user', 'original_url', 'custom_alias']]
    
    def __str__(self):
        return f"{self.short_code or self.custom_alias} -> {self.original_url}"
    
    @property
    def is_expired(self):
        """Check if the URL has expired."""
        if self.expires_at:
            return timezone.now() > self.expires_at
        return False
    
    @property
    def short_url(self):
        """Generate the full short URL."""
        code = self.custom_alias or self.short_code
        from django.conf import settings
        domain = settings.DOMAIN_NAME
        return f"http://{domain}/api/{code}/"
    
    def increment_click_count(self):
        """Increment the click count for this URL."""
        self.click_count += 1
        self.save(update_fields=['click_count'])
        logger.info(f"URL {self.short_code} clicked. Total clicks: {self.click_count}")


class URLClick(models.Model):
    """
    Model to track individual clicks on shortened URLs.
    Useful for detailed analytics (user agent, IP, referrer, etc.)
    """
    shortened_url = models.ForeignKey(ShortenedURL, on_delete=models.CASCADE, related_name='clicks')
    user_agent = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    referrer = models.URLField(null=True, blank=True)
    clicked_at = models.DateTimeField(auto_now_add=True, db_index=True)
    
    class Meta:
        ordering = ['-clicked_at']
        indexes = [
            models.Index(fields=['shortened_url', 'clicked_at']),
        ]
    
    def __str__(self):
        return f"Click on {self.shortened_url.short_code} at {self.clicked_at}"
