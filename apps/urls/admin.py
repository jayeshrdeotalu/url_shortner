from django.contrib import admin
from .models import ShortenedURL, URLClick


@admin.register(ShortenedURL)
class ShortenedURLAdmin(admin.ModelAdmin):
    list_display = ['short_code', 'custom_alias', 'user', 'click_count', 'created_at', 'is_active']
    list_filter = ['created_at', 'is_active', 'expires_at']
    search_fields = ['short_code', 'custom_alias', 'original_url', 'user__email']
    readonly_fields = ['short_code', 'click_count', 'created_at']
    fieldsets = (
        ('URL Information', {'fields': ('user', 'original_url', 'short_code', 'custom_alias')}),
        ('Analytics', {'fields': ('click_count', 'created_at')}),
        ('Status', {'fields': ('is_active', 'expires_at')}),
    )


@admin.register(URLClick)
class URLClickAdmin(admin.ModelAdmin):
    list_display = ['shortened_url', 'ip_address', 'clicked_at']
    list_filter = ['clicked_at']
    search_fields = ['shortened_url__short_code', 'ip_address']
    readonly_fields = ['shortened_url', 'user_agent', 'ip_address', 'referrer', 'clicked_at']
