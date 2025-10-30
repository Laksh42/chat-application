"""
Pytest configuration and fixtures.

This module provides shared fixtures for testing the application.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.storage.memory import storage


@pytest.fixture
def client():
    """
    Provide a test client for the FastAPI application.

    Yields:
        TestClient: FastAPI test client

    Example:
        >>> def test_health(client):
        ...     response = client.get("/health")
        ...     assert response.status_code == 200
    """
    # TODO: Implement test client fixture
    # Step 1: Create TestClient(app)
    # Step 2: Yield client for tests
    # Step 3: Clean up after test
    pass


@pytest.fixture(autouse=True)
def clear_storage():
    """
    Automatically clear storage before each test.

    This fixture ensures test isolation by clearing all in-memory data
    before each test runs.

    Yields:
        None: Yields control to test, then clears storage
    """
    # TODO: Implement storage clearing
    # Step 1: Clear storage before test
    # Step 2: Yield to allow test to run
    # Step 3: Clear storage after test
    pass


@pytest.fixture
def sample_user_data():
    """
    Provide sample user data for testing.

    Returns:
        dict: Sample user creation data

    Example:
        >>> def test_create_user(client, sample_user_data):
        ...     response = client.post("/users", json=sample_user_data)
    """
    return {
        "username": "test_user_123"
    }


@pytest.fixture
def sample_message_data():
    """
    Provide sample message data for testing.

    Note: Requires creating users first and using their IDs.

    Returns:
        dict: Sample message creation data template

    Example:
        >>> def test_send_message(client, sample_message_data):
        ...     # Create users first, then send message
    """
    return {
        "sender_id": "",  # To be filled by test
        "receiver_id": "",  # To be filled by test
        "content": "Test message content"
    }


@pytest.fixture
def create_test_users(client):
    """
    Create two test users and return their IDs.

    Args:
        client: Test client fixture

    Returns:
        tuple[str, str]: (user1_id, user2_id)

    Example:
        >>> def test_conversation(client, create_test_users):
        ...     user1_id, user2_id = create_test_users
    """
    # TODO: Implement test user creation
    # Step 1: Create user1 via POST /users
    # Step 2: Create user2 via POST /users
    # Step 3: Extract and return both user IDs
    pass
