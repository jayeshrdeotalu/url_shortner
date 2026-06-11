"""
Utility module for generating short codes for URLs.
"""
import random
import string


def generate_short_code(length=7):
    """
    Generate a random short code for a URL.
    
    Args:
        length (int): Length of the short code (default: 7)
    
    Returns:
        str: A random alphanumeric short code
    
    Example:
        >>> code = generate_short_code()
        >>> len(code)
        7
        >>> code.isalnum()
        True
    """
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))


def generate_custom_alias(alias):
    """
    Validate and format a custom alias.
    
    Args:
        alias (str): The custom alias to format
    
    Returns:
        str: Formatted alias (lowercase, no spaces)
    """
    # Convert to lowercase and remove spaces
    formatted = alias.lower().replace(' ', '-')
    
    # Remove special characters except hyphens and underscores
    import re
    formatted = re.sub(r'[^a-z0-9_-]', '', formatted)
    
    return formatted
