# Chat Messaging Service API

A lightweight REST API backend for a one-on-one messaging application built with FastAPI. Users can register, send direct messages, and retrieve conversations using simple HTTP requests.

## 🎯 Project Overview

This is a minimal viable product (MVP) demonstrating clean API design with in-memory storage. The application provides core messaging functionality without authentication, encryption, or persistent storage.

### Key Features

- ✅ User registration with unique usernames
- ✅ Send messages between registered users
- ✅ Retrieve user inbox (all messages)
- ✅ View conversation history between two users
- ✅ List all registered users
- ✅ Message metadata (timestamps, read status)
- ✅ Auto-generated API documentation (Swagger/ReDoc)

### Technical Stack

- **Framework**: FastAPI (Python 3.9+)
- **Validation**: Pydantic v2
- **Storage**: In-memory (Python dictionaries/lists)
- **Testing**: pytest with httpx
- **Server**: Uvicorn ASGI server

## 📁 Project Structure

```
chat/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py          # Pydantic models for validation
│   ├── services/
│   │   ├── __init__.py
│   │   ├── user_service.py     # User business logic
│   │   └── message_service.py  # Message business logic
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── users.py            # User endpoints
│   │   └── messages.py         # Message endpoints
│   ├── storage/
│   │   ├── __init__.py
│   │   └── memory.py           # In-memory data storage
│   └── utils/
│       ├── __init__.py
│       └── validators.py       # Validation helpers
├── tests/
│   ├── __init__.py
│   ├── conftest.py             # Pytest fixtures
│   ├── test_users.py           # User endpoint tests
│   └── test_messages.py        # Message endpoint tests
├── requirements.txt
├── README.md
└── CLAUDE.md                   # Development guidelines
```

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- pip3 package manager

### Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd /Users/lakshay/Vibe/chat
   ```

2. **Install dependencies**:
   ```bash
   pip3 install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python3 -m uvicorn app.main:app --reload
   ```

   Or use the built-in runner:
   ```bash
   python3 app/main.py
   ```

4. **Verify the server is running**:
   - Health check: http://localhost:8000/health
   - API documentation: http://localhost:8000/docs
   - Alternative docs: http://localhost:8000/redoc

## 📚 API Documentation

### Base URL
```
http://localhost:8000
```

### Health Check
```http
GET /health
```
Returns API health status.

### User Endpoints

#### Create User
```http
POST /users
Content-Type: application/json

{
  "username": "alice_2024"
}
```

**Response (201 Created)**:
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "username": "alice_2024",
  "created_at": "2025-10-30T14:23:45.123456"
}
```

#### List All Users
```http
GET /users
```

**Response (200 OK)**:
```json
{
  "users": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "username": "alice_2024",
      "created_at": "2025-10-30T14:23:45.123456"
    }
  ],
  "count": 1
}
```

### Message Endpoints

#### Send Message
```http
POST /messages
Content-Type: application/json

{
  "sender_id": "550e8400-e29b-41d4-a716-446655440000",
  "receiver_id": "6fa459ea-ee8a-3ca4-894e-db77e160355e",
  "content": "Hey, how are you?"
}
```

**Response (201 Created)**:
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "sender_id": "550e8400-e29b-41d4-a716-446655440000",
  "receiver_id": "6fa459ea-ee8a-3ca4-894e-db77e160355e",
  "content": "Hey, how are you?",
  "timestamp": "2025-10-30T14:25:10.789123",
  "is_read": false
}
```

#### Get User Messages (Inbox)
```http
GET /messages/{user_id}?limit=10&offset=0
```

Returns all messages for a user (sent + received), sorted newest first.

#### Get Conversation
```http
GET /messages/conversations/{user_id_1}/{user_id_2}
```

Returns all messages between two users, sorted oldest first (chronological).

## 🧪 Testing

### Run All Tests
```bash
pytest
```

### Run Specific Test File
```bash
pytest tests/test_users.py
pytest tests/test_messages.py
```

### Run with Coverage
```bash
pytest --cov=app tests/
```

### Run with Verbose Output
```bash
pytest -v
```

## 📋 Data Validation Rules

### Username
- **Length**: 3-20 characters
- **Format**: Alphanumeric and underscores only (`[a-zA-Z0-9_]`)
- **Uniqueness**: Must be unique (case-sensitive)

### Message Content
- **Length**: 1-1000 characters (after trimming whitespace)
- **Required**: Cannot be empty or whitespace-only
- **Format**: Plain text

### User IDs
- **Format**: Valid UUID4 string
- **Existence**: Must reference existing users

## 🔄 Development Workflow

### Phase 1: Storage Implementation
Implement the in-memory storage layer in `app/storage/memory.py`.

### Phase 2: Service Layer Implementation
Implement business logic in:
- `app/services/user_service.py`
- `app/services/message_service.py`

### Phase 3: Router Implementation
Connect services to endpoints in:
- `app/routers/users.py`
- `app/routers/messages.py`

### Phase 4: Testing
Implement tests in `tests/` directory following the test stubs.

### Phase 5: Polish
- Add error handling
- Improve logging
- Validate edge cases

## ⚠️ Important Notes

### What This Project Includes
- ✅ REST API with FastAPI
- ✅ In-memory data storage
- ✅ Request/response validation
- ✅ Auto-generated API docs
- ✅ Basic error handling
- ✅ Unit tests structure

### What This Project Does NOT Include
- ❌ Authentication/Authorization
- ❌ Database persistence
- ❌ Message encryption
- ❌ WebSocket/real-time updates
- ❌ Message editing or deletion
- ❌ File attachments
- ❌ Group chats
- ❌ Rate limiting

### Known Limitations
- **Data Persistence**: All data is lost on server restart
- **Thread Safety**: Not implemented (acceptable for MVP)
- **Scalability**: Single instance only, no horizontal scaling
- **Security**: No authentication or encryption

## 🛠️ Troubleshooting

### Port Already in Use
If port 8000 is already in use:
```bash
python3 -m uvicorn app.main:app --reload --port 8001
```

### Import Errors
Ensure you're running from the project root and have installed all dependencies:
```bash
pip3 install -r requirements.txt
```

### Tests Failing
Make sure storage is cleared between tests (handled by `conftest.py` fixture).

## 📖 Additional Resources

- FastAPI Documentation: https://fastapi.tiangolo.com/
- Pydantic Documentation: https://docs.pydantic.dev/
- Pytest Documentation: https://docs.pytest.org/

## 👥 Contributing

This is a learning/demo project. Follow the guidelines in `CLAUDE.md` for:
- Code style (PEP 8)
- Documentation standards
- Testing requirements
- Best practices

## 📄 License

This is an educational project with no specific license.
