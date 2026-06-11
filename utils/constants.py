"""
Application constants and configuration values.
"""

# Short Code Generation
SHORT_CODE_LENGTH = 7  # Length of auto-generated short codes
SHORT_CODE_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"

# URL Validation
MIN_URL_LENGTH = 10
MAX_URL_LENGTH = 2048  # Max length for original_url field
MIN_SHORT_CODE_LENGTH = 3
MAX_SHORT_CODE_LENGTH = 20

# Custom Alias Validation
MIN_ALIAS_LENGTH = 3
MAX_ALIAS_LENGTH = 20

# URL Expiry
DEFAULT_EXPIRY_DAYS = None  # None means no expiry
MAX_EXPIRY_DAYS = 3650  # ~10 years

# Click Tracking
TRACK_CLICKS_ENABLED = True
TRACK_USER_AGENT = True
TRACK_REFERRER = True
TRACK_IP_ADDRESS = True

# Analytics
ANALYTICS_RETENTION_DAYS = 90  # Keep click data for 90 days
CLICKS_BY_DATE_LOOKBACK_DAYS = 30  # Show last 30 days of data

# Pagination
DEFAULT_PAGE_SIZE = 10
MAX_PAGE_SIZE = 100

# Rate Limiting (for future implementation)
RATE_LIMIT_ENABLED = False
RATE_LIMIT_REQUESTS_PER_MINUTE = 60

# Cache Settings (for future implementation)
CACHE_ENABLED = False
CACHE_TIMEOUT_SECONDS = 3600  # 1 hour
CACHE_KEY_PREFIX = "url_shortener:"

# User Permissions
MAX_URLS_PER_USER = None  # None means unlimited
ALLOW_CUSTOM_ALIASES = True

# Email Settings (for future notifications)
SEND_EMAIL_ON_URL_CREATED = False
SEND_EMAIL_ON_MILESTONE_CLICKS = False
MILESTONE_CLICK_COUNTS = [10, 100, 1000, 10000]

# API Settings
API_VERSION = "v1"
ENABLE_DOCS = True
DOCS_URL_PREFIX = "api/docs"

# Security
JWT_EXPIRY_MINUTES = 60
JWT_REFRESH_EXPIRY_DAYS = 1
MAX_LOGIN_ATTEMPTS = 5
LOGIN_LOCKOUT_MINUTES = 15

# Logging
LOG_LEVEL = "INFO"
LOG_FILE = "logs/url_shortener.log"
MAX_LOG_FILE_SIZE = 10 * 1024 * 1024  # 10 MB
LOG_BACKUP_COUNT = 5  # Keep 5 backup files
