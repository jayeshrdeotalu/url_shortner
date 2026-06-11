# API Usage Examples

This file contains practical examples of how to use the URL Shortener API.

## Prerequisites

- API running at `http://localhost:8000`
- `curl` or `Postman` installed

## 1. Authentication

### Register a new user

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "testuser",
    "password": "SecurePass123!",
    "password2": "SecurePass123!"
  }'
```

**Response:**
```json
{
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "username": "testuser",
    "created_at": "2024-01-15T10:30:00Z"
  }
}
```

### Login to get JWT tokens

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "SecurePass123!"
  }'
```

**Response:**
```json
{
  "message": "Login successful",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "username": "testuser",
    "created_at": "2024-01-15T10:30:00Z"
  }
}
```

**Save the `access` token for subsequent requests!**

## 2. URL Shortening

### Create a shortened URL

```bash
curl -X POST http://localhost:8000/api/shorten/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "original_url": "https://www.example.com/very/long/url/that/is/hard/to/share",
    "expires_at": "2025-12-31T23:59:59Z"
  }'
```

**Response:**
```json
{
  "message": "URL shortened successfully",
  "data": {
    "id": 1,
    "original_url": "https://www.example.com/very/long/url/that/is/hard/to/share",
    "short_code": "aBc1D2e",
    "custom_alias": null,
    "short_url": "http://localhost:8000/aBc1D2e/",
    "click_count": 0,
    "created_at": "2024-01-15T10:35:00Z",
    "expires_at": "2025-12-31T23:59:59Z",
    "is_active": true,
    "is_expired": false
  }
}
```

### Create a shortened URL with custom alias

```bash
curl -X POST http://localhost:8000/api/shorten/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "original_url": "https://github.com/your-repo",
    "custom_alias": "my-github"
  }'
```

**Response:**
```json
{
  "message": "URL shortened successfully",
  "data": {
    "id": 2,
    "original_url": "https://github.com/your-repo",
    "short_code": "xyz789",
    "custom_alias": "my-github",
    "short_url": "http://localhost:8000/my-github/",
    "click_count": 0,
    "created_at": "2024-01-15T10:36:00Z",
    "expires_at": null,
    "is_active": true,
    "is_expired": false
  }
}
```

### List all your shortened URLs

```bash
curl -X GET http://localhost:8000/api/my-urls/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Response:**
```json
{
  "count": 2,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 2,
      "original_url": "https://github.com/your-repo",
      "short_code": "xyz789",
      "custom_alias": "my-github",
      "short_url": "http://localhost:8000/my-github/",
      "click_count": 0,
      "created_at": "2024-01-15T10:36:00Z",
      "expires_at": null,
      "is_active": true,
      "is_expired": false
    },
    {
      "id": 1,
      "original_url": "https://www.example.com/very/long/url/that/is/hard/to/share",
      "short_code": "aBc1D2e",
      "custom_alias": null,
      "short_url": "http://localhost:8000/aBc1D2e/",
      "click_count": 5,
      "created_at": "2024-01-15T10:35:00Z",
      "expires_at": "2025-12-31T23:59:59Z",
      "is_active": true,
      "is_expired": false
    }
  ]
}
```

### Get a specific URL's details

```bash
curl -X GET http://localhost:8000/api/url/1/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Update a URL (change expiry or status)

```bash
curl -X PUT http://localhost:8000/api/url/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "is_active": false
  }'
```

### Delete a URL

```bash
curl -X DELETE http://localhost:8000/api/url/1/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## 3. URL Redirection

### Redirect using short code

Simply visit the short URL in your browser or make a request:

```bash
curl -L http://localhost:8000/aBc1D2e/
```

This will automatically redirect to the original URL and increment the click count.

### Redirect using custom alias

```bash
curl -L http://localhost:8000/my-github/
```

## 4. Analytics

### Get analytics for a specific URL

```bash
curl -X GET http://localhost:8000/api/analytics/aBc1D2e/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Response:**
```json
{
  "short_code": "aBc1D2e",
  "custom_alias": null,
  "original_url": "https://www.example.com/very/long/url",
  "short_url": "http://localhost:8000/aBc1D2e/",
  "total_clicks": 5,
  "created_at": "2024-01-15T10:35:00Z",
  "expires_at": "2025-12-31T23:59:59Z",
  "clicks_by_date": [
    {
      "date": "2024-01-15",
      "count": 5
    }
  ],
  "top_referrers": [
    {
      "referrer": "https://twitter.com",
      "count": 3
    },
    {
      "referrer": null,
      "count": 2
    }
  ],
  "top_user_agents": [
    {
      "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36...",
      "count": 5
    }
  ]
}
```

### Get summary analytics for all your URLs

```bash
curl -X GET http://localhost:8000/api/analytics/summary/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Response:**
```json
{
  "total_urls": 2,
  "total_clicks": 42,
  "average_clicks_per_url": 21.0,
  "most_clicked_url": {
    "short_code": "aBc1D2e",
    "original_url": "https://www.example.com/very/long/url",
    "clicks": 25
  },
  "least_clicked_url": {
    "short_code": "xyz789",
    "original_url": "https://github.com/your-repo",
    "clicks": 17
  },
  "urls": [
    {
      "id": 1,
      "short_code": "aBc1D2e",
      "custom_alias": null,
      "original_url": "https://www.example.com/very/long/url",
      "short_url": "http://localhost:8000/aBc1D2e/",
      "click_count": 25,
      "created_at": "2024-01-15T10:35:00Z"
    },
    {
      "id": 2,
      "short_code": "xyz789",
      "custom_alias": "my-github",
      "original_url": "https://github.com/your-repo",
      "short_url": "http://localhost:8000/my-github/",
      "click_count": 17,
      "created_at": "2024-01-15T10:36:00Z"
    }
  ]
}
```

## 5. Using Python

```python
import requests

BASE_URL = "http://localhost:8000"

# Register
response = requests.post(f"{BASE_URL}/api/auth/register/", json={
    "email": "user@example.com",
    "username": "testuser",
    "password": "SecurePass123!",
    "password2": "SecurePass123!"
})
print(response.json())

# Login
response = requests.post(f"{BASE_URL}/api/auth/login/", json={
    "email": "user@example.com",
    "password": "SecurePass123!"
})
tokens = response.json()
access_token = tokens['access']

# Create short URL
headers = {"Authorization": f"Bearer {access_token}"}
response = requests.post(f"{BASE_URL}/api/shorten/", 
    headers=headers,
    json={"original_url": "https://example.com/long/url"}
)
short_url_data = response.json()['data']
print(f"Short URL: {short_url_data['short_url']}")

# List URLs
response = requests.get(f"{BASE_URL}/api/my-urls/", headers=headers)
urls = response.json()['results']
print(f"You have {len(urls)} shortened URLs")

# Get analytics
short_code = short_url_data['short_code']
response = requests.get(f"{BASE_URL}/api/analytics/{short_code}/", headers=headers)
analytics = response.json()
print(f"Total clicks: {analytics['total_clicks']}")
```

## 6. Using JavaScript/Fetch

```javascript
const BASE_URL = "http://localhost:8000";
let accessToken = "";

// Register
async function register() {
    const response = await fetch(`${BASE_URL}/api/auth/register/`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            email: "user@example.com",
            username: "testuser",
            password: "SecurePass123!",
            password2: "SecurePass123!"
        })
    });
    return response.json();
}

// Login
async function login() {
    const response = await fetch(`${BASE_URL}/api/auth/login/`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            email: "user@example.com",
            password: "SecurePass123!"
        })
    });
    const data = response.json();
    accessToken = data.access;
    return data;
}

// Create short URL
async function createShortURL(originalURL) {
    const response = await fetch(`${BASE_URL}/api/shorten/`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${accessToken}`
        },
        body: JSON.stringify({ original_url: originalURL })
    });
    return response.json();
}

// List URLs
async function listURLs() {
    const response = await fetch(`${BASE_URL}/api/my-urls/`, {
        headers: { "Authorization": `Bearer ${accessToken}` }
    });
    return response.json();
}

// Usage
await register();
await login();
const shortURL = await createShortURL("https://example.com/long/url");
console.log("Short URL:", shortURL.data.short_url);
```

## Common HTTP Status Codes

- **200 OK**: Request successful
- **201 Created**: Resource created successfully
- **204 No Content**: Delete successful
- **400 Bad Request**: Invalid input data
- **401 Unauthorized**: Missing or invalid JWT token
- **404 Not Found**: Resource not found
- **410 Gone**: URL expired or deactivated

## Tips

1. Always include the `Authorization: Bearer {access_token}` header for authenticated endpoints
2. URLs automatically increment click counts when accessed
3. Custom aliases must be unique across all users
4. URLs can be set to expire with the `expires_at` field
5. Check the `/api/docs/` endpoint for interactive API documentation
6. All timestamps are in ISO 8601 format (UTC timezone)
