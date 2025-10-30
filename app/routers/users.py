"""
API endpoints for user management.

This module defines FastAPI routes for user-related operations including
registration and user listing.
"""

from fastapi import APIRouter, HTTPException, status
import logging

from app.models.schemas import UserCreate, UserResponse, UsersListResponse
from app.services.user_service import user_service

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/users",
    tags=["users"],
    responses={
        400: {"description": "Bad Request - Validation error"},
        404: {"description": "Not Found - User doesn't exist"},
        409: {"description": "Conflict - Username already taken"}
    }
)


@router.post(
    "",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new user",
    response_description="User created successfully"
)
async def create_user(user_data: UserCreate) -> UserResponse:
    """
    Register a new user with a unique username.

    This endpoint handles user registration by:
    1. Validating username format (3-20 chars, alphanumeric + underscore)
    2. Checking username uniqueness
    3. Generating UUID and timestamp
    4. Storing user in memory
    5. Returning created user object

    Args:
        user_data (UserCreate): User registration data with username

    Returns:
        UserResponse: Created user with ID and creation timestamp

    Raises:
        HTTPException(400): When username format is invalid
        HTTPException(409): When username already exists

    Example Request:
        POST /users
        {
            "username": "alice_2024"
        }

    Example Response:
        {
            "id": "550e8400-e29b-41d4-a716-446655440000",
            "username": "alice_2024",
            "created_at": "2025-10-30T14:23:45.123456"
        }
    """
    # TODO: Implement endpoint logic
    # Step 1: Try to create user using user_service.create_user()
    # Step 2: Catch ValueError for duplicate username
    # Step 3: Raise HTTPException(409) for duplicate
    # Step 4: Return created user
    # Step 5: Log successful creation
    pass


@router.get(
    "",
    response_model=UsersListResponse,
    status_code=status.HTTP_200_OK,
    summary="List all users",
    response_description="List of all registered users"
)
async def list_users() -> UsersListResponse:
    """
    Retrieve a list of all registered users.

    This endpoint returns all users currently in the system with their
    basic information. No pagination in MVP (can be added later).

    Returns:
        UsersListResponse: List of users with count metadata

    Example Request:
        GET /users

    Example Response:
        {
            "users": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "username": "alice_2024",
                    "created_at": "2025-10-30T14:23:45.123456"
                },
                {
                    "id": "6fa459ea-ee8a-3ca4-894e-db77e160355e",
                    "username": "bob_smith",
                    "created_at": "2025-10-30T14:24:12.987654"
                }
            ],
            "count": 2
        }
    """
    # TODO: Implement endpoint logic
    # Step 1: Call user_service.get_all_users()
    # Step 2: Return users list response
    # Step 3: Log request
    pass


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK,
    summary="Get user by ID",
    response_description="User details"
)
async def get_user(user_id: str) -> UserResponse:
    """
    Retrieve a specific user by their UUID.

    Args:
        user_id (str): UUID of the user to retrieve

    Returns:
        UserResponse: User details

    Raises:
        HTTPException(400): When user_id format is invalid
        HTTPException(404): When user not found

    Example Request:
        GET /users/550e8400-e29b-41d4-a716-446655440000

    Example Response:
        {
            "id": "550e8400-e29b-41d4-a716-446655440000",
            "username": "alice_2024",
            "created_at": "2025-10-30T14:23:45.123456"
        }
    """
    # TODO: Implement endpoint logic
    # Step 1: Validate UUID format (optional, can use utils.validators)
    # Step 2: Try to get user using user_service.get_user_by_id()
    # Step 3: Catch ValueError for not found
    # Step 4: Raise HTTPException(404) if not found
    # Step 5: Return user response
    pass
