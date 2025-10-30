"""
Data models and schemas for the chat messaging service.

This module defines Pydantic models for request/response validation
and internal data structures for User and Message entities.
"""

from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field, field_validator
import re


# ============================================================================
# User Schemas
# ============================================================================

class UserCreate(BaseModel):
    """
    Request schema for creating a new user.

    Validates username format and length constraints according to business rules:
    - Length: 3-20 characters
    - Format: Alphanumeric characters and underscores only

    Attributes:
        username (str): Unique username for the user

    Example:
        >>> user = UserCreate(username="alice_2024")
        >>> user.username
        'alice_2024'
    """
    username: str = Field(
        ...,
        min_length=3,
        max_length=20,
        pattern=r"^[a-zA-Z0-9_]+$",
        description="Username must be 3-20 characters, alphanumeric and underscores only"
    )

    @field_validator('username')
    @classmethod
    def validate_username_format(cls, v: str) -> str:
        """
        Validate username matches required pattern.

        Args:
            v (str): Username to validate

        Returns:
            str: Validated username

        Raises:
            ValueError: If username doesn't match pattern
        """
        if not re.match(r'^[a-zA-Z0-9_]{3,20}$', v):
            raise ValueError(
                'Username must be 3-20 characters and contain only '
                'letters, numbers, and underscores'
            )
        return v


class UserResponse(BaseModel):
    """
    Response schema for user data.

    Represents a user entity with all server-generated fields included.
    Used in API responses for user creation and retrieval.

    Attributes:
        id (str): UUID4 identifier for the user
        username (str): Unique username
        created_at (datetime): Timestamp when user was created

    Example:
        >>> user = UserResponse(
        ...     id="550e8400-e29b-41d4-a716-446655440000",
        ...     username="alice_2024",
        ...     created_at=datetime.utcnow()
        ... )
    """
    id: str = Field(..., description="UUID4 identifier")
    username: str = Field(..., description="Unique username")
    created_at: datetime = Field(..., description="User creation timestamp")

    model_config = {
        "json_schema_extra": {
            "example": {
                "id": "550e8400-e29b-41d4-a716-446655440000",
                "username": "alice_2024",
                "created_at": "2025-10-30T14:23:45.123456"
            }
        }
    }


class UsersListResponse(BaseModel):
    """
    Response schema for listing all users.

    Provides a paginated or full list of users with count metadata.

    Attributes:
        users (List[UserResponse]): List of user objects
        count (int): Total number of users returned

    Example:
        >>> response = UsersListResponse(users=[user1, user2], count=2)
    """
    users: List[UserResponse] = Field(..., description="List of users")
    count: int = Field(..., description="Total number of users")


# ============================================================================
# Message Schemas
# ============================================================================

class MessageCreate(BaseModel):
    """
    Request schema for sending a message.

    Validates message content and user IDs according to business rules:
    - Content: 1-1000 characters after trimming whitespace
    - sender_id and receiver_id must be valid UUIDs

    Attributes:
        sender_id (str): UUID of the sending user
        receiver_id (str): UUID of the receiving user
        content (str): Message text content

    Example:
        >>> msg = MessageCreate(
        ...     sender_id="550e8400-e29b-41d4-a716-446655440000",
        ...     receiver_id="6fa459ea-ee8a-3ca4-894e-db77e160355e",
        ...     content="Hey, how are you?"
        ... )
    """
    sender_id: str = Field(..., description="UUID of sender")
    receiver_id: str = Field(..., description="UUID of receiver")
    content: str = Field(
        ...,
        min_length=1,
        max_length=1000,
        description="Message content (1-1000 characters)"
    )

    @field_validator('content')
    @classmethod
    def validate_content_not_empty(cls, v: str) -> str:
        """
        Validate content is not empty or whitespace-only after stripping.

        Args:
            v (str): Content to validate

        Returns:
            str: Stripped content

        Raises:
            ValueError: If content is empty after stripping
        """
        stripped = v.strip()
        if not stripped:
            raise ValueError('Message content cannot be empty or whitespace-only')
        if len(stripped) > 1000:
            raise ValueError('Message content cannot exceed 1000 characters')
        return stripped


class MessageResponse(BaseModel):
    """
    Response schema for message data.

    Represents a message entity with all server-generated fields included.
    Used in API responses for message creation and retrieval.

    Attributes:
        id (str): UUID4 identifier for the message
        sender_id (str): UUID of the sending user
        receiver_id (str): UUID of the receiving user
        content (str): Message text content
        timestamp (datetime): When the message was created
        is_read (bool): Whether the message has been read

    Example:
        >>> msg = MessageResponse(
        ...     id="123e4567-e89b-12d3-a456-426614174000",
        ...     sender_id="550e8400-e29b-41d4-a716-446655440000",
        ...     receiver_id="6fa459ea-ee8a-3ca4-894e-db77e160355e",
        ...     content="Hey!",
        ...     timestamp=datetime.utcnow(),
        ...     is_read=False
        ... )
    """
    id: str = Field(..., description="UUID4 identifier")
    sender_id: str = Field(..., description="UUID of sender")
    receiver_id: str = Field(..., description="UUID of receiver")
    content: str = Field(..., description="Message content")
    timestamp: datetime = Field(..., description="Message creation timestamp")
    is_read: bool = Field(default=False, description="Read status")

    model_config = {
        "json_schema_extra": {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "sender_id": "550e8400-e29b-41d4-a716-446655440000",
                "receiver_id": "6fa459ea-ee8a-3ca4-894e-db77e160355e",
                "content": "Hey, how are you doing?",
                "timestamp": "2025-10-30T14:25:10.789123",
                "is_read": False
            }
        }
    }


class MessagesListResponse(BaseModel):
    """
    Response schema for listing messages.

    Used for user inbox view (all messages for a user).

    Attributes:
        messages (List[MessageResponse]): List of message objects
        count (int): Total number of messages returned

    Example:
        >>> response = MessagesListResponse(messages=[msg1, msg2], count=2)
    """
    messages: List[MessageResponse] = Field(..., description="List of messages")
    count: int = Field(..., description="Total number of messages")


class ConversationResponse(BaseModel):
    """
    Response schema for conversation between two users.

    Includes all messages exchanged between two users plus participant metadata.

    Attributes:
        messages (List[MessageResponse]): Chronologically ordered messages
        count (int): Total number of messages in conversation
        participants (dict): Dictionary with user_1 and user_2 UUIDs

    Example:
        >>> response = ConversationResponse(
        ...     messages=[msg1, msg2],
        ...     count=2,
        ...     participants={"user_1": "uuid1", "user_2": "uuid2"}
        ... )
    """
    messages: List[MessageResponse] = Field(..., description="Conversation messages")
    count: int = Field(..., description="Number of messages")
    participants: dict = Field(..., description="User IDs of conversation participants")


# ============================================================================
# Internal Data Models (for in-memory storage)
# ============================================================================

class User(BaseModel):
    """
    Internal data model for User entity.

    Used for in-memory storage. Contains all user data including server-generated fields.

    Attributes:
        id (str): UUID4 identifier
        username (str): Unique username
        created_at (datetime): Creation timestamp
    """
    id: str
    username: str
    created_at: datetime


class Message(BaseModel):
    """
    Internal data model for Message entity.

    Used for in-memory storage. Contains all message data including metadata.

    Attributes:
        id (str): UUID4 identifier
        sender_id (str): UUID of sender
        receiver_id (str): UUID of receiver
        content (str): Message content
        timestamp (datetime): Creation timestamp
        is_read (bool): Read status flag
    """
    id: str
    sender_id: str
    receiver_id: str
    content: str
    timestamp: datetime
    is_read: bool = False
