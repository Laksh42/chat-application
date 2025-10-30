"""
API endpoints for message management.

This module defines FastAPI routes for message-related operations including
sending messages, retrieving user inboxes, and fetching conversations.
"""

from typing import Optional
from fastapi import APIRouter, HTTPException, Query, status
import logging

from app.models.schemas import (
    MessageCreate,
    MessageResponse,
    MessagesListResponse,
    ConversationResponse
)
from app.services.message_service import message_service

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/messages",
    tags=["messages"],
    responses={
        400: {"description": "Bad Request - Validation error"},
        404: {"description": "Not Found - Resource doesn't exist"}
    }
)


@router.post(
    "",
    response_model=MessageResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Send a message",
    response_description="Message sent successfully"
)
async def send_message(message_data: MessageCreate) -> MessageResponse:
    """
    Send a text message from one user to another.

    This endpoint handles message sending by:
    1. Validating sender exists
    2. Validating receiver exists
    3. Validating content (1-1000 chars, non-empty after trim)
    4. Generating UUID and timestamp
    5. Storing message in memory
    6. Returning created message

    Args:
        message_data (MessageCreate): Message data with sender, receiver, content

    Returns:
        MessageResponse: Created message with server-generated fields

    Raises:
        HTTPException(400): When content is invalid or UUID format wrong
        HTTPException(404): When sender or receiver not found

    Example Request:
        POST /messages
        {
            "sender_id": "550e8400-e29b-41d4-a716-446655440000",
            "receiver_id": "6fa459ea-ee8a-3ca4-894e-db77e160355e",
            "content": "Hey, how are you doing?"
        }

    Example Response:
        {
            "id": "123e4567-e89b-12d3-a456-426614174000",
            "sender_id": "550e8400-e29b-41d4-a716-446655440000",
            "receiver_id": "6fa459ea-ee8a-3ca4-894e-db77e160355e",
            "content": "Hey, how are you doing?",
            "timestamp": "2025-10-30T14:25:10.789123",
            "is_read": false
        }
    """
    # TODO: Implement endpoint logic
    # Step 1: Try to send message using message_service.send_message()
    # Step 2: Catch ValueError for user not found or invalid content
    # Step 3: Raise appropriate HTTPException (404 for users, 400 for content)
    # Step 4: Return created message
    # Step 5: Log successful message send
    pass


@router.get(
    "/{user_id}",
    response_model=MessagesListResponse,
    status_code=status.HTTP_200_OK,
    summary="Get messages for user",
    response_description="User's inbox messages"
)
async def get_user_messages(
    user_id: str,
    limit: Optional[int] = Query(None, ge=1, description="Maximum messages to return"),
    offset: int = Query(0, ge=0, description="Number of messages to skip")
) -> MessagesListResponse:
    """
    Retrieve all messages for a specific user (inbox view).

    Returns messages where user is either sender or receiver,
    sorted by timestamp descending (newest first). Supports pagination
    via limit and offset parameters.

    Args:
        user_id (str): UUID of the user
        limit (Optional[int]): Maximum number of messages to return
        offset (int): Number of messages to skip (default: 0)

    Returns:
        MessagesListResponse: List of messages with count

    Raises:
        HTTPException(400): When user_id format is invalid
        HTTPException(404): When user not found

    Example Request:
        GET /messages/550e8400-e29b-41d4-a716-446655440000?limit=10&offset=0

    Example Response:
        {
            "messages": [
                {
                    "id": "789e4567-e89b-12d3-a456-426614174999",
                    "sender_id": "6fa459ea-ee8a-3ca4-894e-db77e160355e",
                    "receiver_id": "550e8400-e29b-41d4-a716-446655440000",
                    "content": "I'm doing great, thanks!",
                    "timestamp": "2025-10-30T14:26:00.123456",
                    "is_read": false
                }
            ],
            "count": 1
        }
    """
    # TODO: Implement endpoint logic
    # Step 1: Validate UUID format (optional)
    # Step 2: Try to get messages using message_service.get_messages_for_user()
    # Step 3: Catch ValueError for user not found
    # Step 4: Raise HTTPException(404) if user not found
    # Step 5: Return messages list response
    pass


@router.get(
    "/conversations/{user_id_1}/{user_id_2}",
    response_model=ConversationResponse,
    status_code=status.HTTP_200_OK,
    summary="Get conversation between two users",
    response_description="Conversation history"
)
async def get_conversation(
    user_id_1: str,
    user_id_2: str,
    limit: Optional[int] = Query(None, ge=1, description="Maximum messages to return"),
    offset: int = Query(0, ge=0, description="Number of messages to skip")
) -> ConversationResponse:
    """
    Retrieve all messages exchanged between two specific users.

    Returns messages sorted chronologically (oldest first) for chat view.
    Includes participant metadata for context.

    Args:
        user_id_1 (str): UUID of first user
        user_id_2 (str): UUID of second user
        limit (Optional[int]): Maximum number of messages to return
        offset (int): Number of messages to skip (default: 0)

    Returns:
        ConversationResponse: Conversation messages with participant info

    Raises:
        HTTPException(400): When user ID format is invalid
        HTTPException(404): When either user not found

    Example Request:
        GET /messages/conversations/550e8400-e29b-41d4-a716-446655440000/6fa459ea-ee8a-3ca4-894e-db77e160355e

    Example Response:
        {
            "messages": [
                {
                    "id": "123e4567-e89b-12d3-a456-426614174000",
                    "sender_id": "550e8400-e29b-41d4-a716-446655440000",
                    "receiver_id": "6fa459ea-ee8a-3ca4-894e-db77e160355e",
                    "content": "Hey, how are you doing?",
                    "timestamp": "2025-10-30T14:25:10.789123",
                    "is_read": true
                }
            ],
            "count": 1,
            "participants": {
                "user_1": "550e8400-e29b-41d4-a716-446655440000",
                "user_2": "6fa459ea-ee8a-3ca4-894e-db77e160355e"
            }
        }
    """
    # TODO: Implement endpoint logic
    # Step 1: Validate UUID formats (optional)
    # Step 2: Try to get conversation using message_service.get_conversation()
    # Step 3: Catch ValueError for users not found
    # Step 4: Raise HTTPException(404) with appropriate message
    # Step 5: Return conversation response
    pass
