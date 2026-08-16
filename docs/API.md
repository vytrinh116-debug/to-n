# API Documentation

## Base URL

```
http://localhost:8000/api/v1
```

## Authentication

Currently, the API does not require authentication. This may change in future versions.

## Endpoints

### Health Check

#### Ping

```http
GET /health/ping
```

**Response:**

```json
{
  "status": "alive",
  "timestamp": "2024-01-01T12:00:00.000000"
}
```

#### Status

```http
GET /health/status
```

**Response:**

```json
{
  "status": "healthy",
  "database": "connected",
  "ai_engine": "ready",
  "timestamp": "2024-01-01T12:00:00.000000"
}
```

### Error Detection

#### Detect Errors

```http
POST /errors/detect
Content-Type: application/json
```

**Request Body:**

```json
{
  "title": "String - Problem title",
  "description": "String - Problem description",
  "code": "String (optional) - Code to analyze",
  "language": "String (optional) - Programming language (default: python)",
  "context": "String (optional) - Additional context"
}
```

**Response:**

```json
{
  "status": "success",
  "title": "Check Even Number",
  "errors": [
    {
      "type": "logic",
      "severity": "high",
      "line": 2,
      "message": "Logic error: Should return n % 2 == 0",
      "suggestion": "Change == 1 to == 0"
    }
  ],
  "analysis": "Detailed analysis text...",
  "confidence": 0.95
}
```

#### Get Error Types

```http
GET /errors/types
```

**Response:**

```json
{
  "error_types": [
    "logic",
    "syntax",
    "algorithm",
    "data",
    "performance",
    "semantic"
  ]
}
```

#### Get Supported Languages

```http
GET /errors/languages
```

**Response:**

```json
{
  "languages": [
    "python",
    "javascript",
    "java",
    "cpp",
    "csharp",
    "go",
    "rust",
    "php"
  ]
}
```

## Error Responses

### 400 Bad Request

```json
{
  "detail": "Validation error message"
}
```

### 500 Internal Server Error

```json
{
  "detail": "Error analysis failed: [error message]"
}
```

## Examples

### Example 1: Python Logic Error

```bash
curl -X POST http://localhost:8000/api/v1/errors/detect \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Check Even Number",
    "description": "Function to check if a number is even",
    "code": "def is_even(n):\n    return n % 2 == 1",
    "language": "python"
  }'
```

### Example 2: Algorithm Description

```bash
curl -X POST http://localhost:8000/api/v1/errors/detect \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Fibonacci Algorithm",
    "description": "Generate first n Fibonacci numbers using recursion",
    "language": "python"
  }'
```
