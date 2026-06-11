"""
Utility functions for URL validation.
"""
import validators


def validate_url(url):
    """
    Validate if a URL is properly formatted.
    
    Args:
        url (str): The URL to validate
    
    Returns:
        bool: True if valid, False otherwise
    """
    if not url:
        return False
    
    # Check basic URL validity
    is_valid = validators.url(url)
    return is_valid is True


def validate_short_code(code):
    """
    Validate if a custom short code is valid.
    Must be alphanumeric and 3-20 characters long.
    
    Args:
        code (str): The short code to validate
    
    Returns:
        bool: True if valid, False otherwise
    """
    if not code or len(code) < 3 or len(code) > 20:
        return False
    
    # Allow alphanumeric and underscores
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]+$', code))
