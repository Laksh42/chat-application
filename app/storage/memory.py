"""
In-memory storage for users and messages.

This module provides thread-safe in-memory data structures for storing
users and messages. Data persists only during application runtime and
is lost on server restart.

Storage Architecture:
- users: Dict[str, User] - User objects indexed by UUID
- messages: List[Message] - All messages in chronological order
- username_index: Dict[str, str] - Username to user_id mapping for uniqueness checks
"""

from typing import Dict, List, Optional
import logging

from app.models.schemas import User, Message

logger = logging.getLogger(__name__)


class InMemoryStorage:
    """
    Singleton in-memory storage manager for the messaging application.

    This class manages all in-memory data structures for users and messages.
    It provides methods for CRUD operations on both entities while maintaining
    data integrity constraints (e.g., username uniqueness).

    Attributes:
        users (Dict[str, User]): User storage indexed by user ID
        messages (List[Message]): Message storage in chronological order
        username_index (Dict[str, str]): Maps username to user ID for fast lookups

    Note:
        Thread safety is not implemented in this MVP. In production, consider
        using threading.Lock() or async-safe alternatives.

    Example:
        >>> storage = InMemoryStorage()
        >>> storage.add_user(user)
        >>> user = storage.get_user_by_id(user_id)
    """

    def __init__(self) -> None:
        """
        Initialize empty storage structures.

        Creates three primary data structures:
        - users dict for O(1) user lookup by ID
        - messages list for chronological message storage
        - username_index for O(1) username uniqueness checks
        """
        self.users: Dict[str, User] = {}
        self.messages: List[Message] = []
        self.username_index: Dict[str, str] = {}
        logger.info("Initialized in-memory storage")

    # ========================================================================
    # User Storage Operations
    # ========================================================================

    def add_user(self, user: User) -> None:
        """
        Add a new user to storage.

        Stores user in both users dict and username_index for fast lookups.
        Assumes uniqueness validation has been performed by service layer.

        Args:
            user (User): User object to store

        Returns:
            None

        Example:
            >>> storage.add_user(user)
        """
        # TODO: Implement user addition logic
        # - Add user to self.users[user.id]
        # - Add username mapping to self.username_index[user.username]
        # - Log successful addition
        pass

    def get_user_by_id(self, user_id: str) -> Optional[User]:
        """
        Retrieve a user by their UUID.

        Args:
            user_id (str): UUID of the user to retrieve

        Returns:
            Optional[User]: User object if found, None otherwise

        Example:
            >>> user = storage.get_user_by_id("550e8400-...")
        """
        # TODO: Implement user retrieval by ID
        # - Return self.users.get(user_id)
        pass

    def get_user_by_username(self, username: str) -> Optional[User]:
        """
        Retrieve a user by their username.

        Uses username_index for O(1) lookup, then retrieves full user object.

        Args:
            username (str): Username to search for

        Returns:
            Optional[User]: User object if found, None otherwise

        Example:
            >>> user = storage.get_user_by_username("alice_2024")
        """
        # TODO: Implement user retrieval by username
        # - Get user_id from self.username_index.get(username)
        # - If found, return self.users.get(user_id)
        # - Otherwise return None
        pass

    def username_exists(self, username: str) -> bool:
        """
        Check if a username is already taken.

        Args:
            username (str): Username to check

        Returns:
            bool: True if username exists, False otherwise

        Example:
            >>> if storage.username_exists("alice"):
            ...     raise ValueError("Username taken")
        """
        # TODO: Implement username existence check
        # - Return username in self.username_index
        pass

    def get_all_users(self) -> List[User]:
        """
        Retrieve all registered users.

        Returns:
            List[User]: List of all user objects

        Example:
            >>> users = storage.get_all_users()
            >>> len(users)
            5
        """
        # TODO: Implement retrieval of all users
        # - Return list(self.users.values())
        pass

    # ========================================================================
    # Message Storage Operations
    # ========================================================================

    def add_message(self, message: Message) -> None:
        """
        Add a new message to storage.

        Messages are appended in chronological order. Assumes validation
        has been performed by service layer.

        Args:
            message (Message): Message object to store

        Returns:
            None

        Example:
            >>> storage.add_message(message)
        """
        # TODO: Implement message addition logic
        # - Append message to self.messages
        # - Log successful addition
        pass

    def get_message_by_id(self, message_id: str) -> Optional[Message]:
        """
        Retrieve a message by its UUID.

        Note: This is O(n) operation. For production, consider indexing.

        Args:
            message_id (str): UUID of the message to retrieve

        Returns:
            Optional[Message]: Message object if found, None otherwise

        Example:
            >>> msg = storage.get_message_by_id("123e4567-...")
        """
        # TODO: Implement message retrieval by ID
        # - Iterate through self.messages
        # - Return message if message.id == message_id
        # - Return None if not found
        pass

    def get_messages_for_user(
        self,
        user_id: str,
        limit: Optional[int] = None,
        offset: int = 0
    ) -> List[Message]:
        """
        Retrieve all messages for a specific user (sent or received).

        Filters messages where user is sender OR receiver, then sorts by
        timestamp descending (newest first) for inbox view.

        Args:
            user_id (str): UUID of the user
            limit (Optional[int]): Maximum number of messages to return
            offset (int): Number of messages to skip (for pagination)

        Returns:
            List[Message]: List of messages sorted newest first

        Example:
            >>> messages = storage.get_messages_for_user(user_id, limit=10)
        """
        # TODO: Implement message retrieval for user
        # - Filter: msg.sender_id == user_id OR msg.receiver_id == user_id
        # - Sort by timestamp descending
        # - Apply offset and limit
        # - Return filtered list
        pass

    def get_conversation(
        self,
        user_id_1: str,
        user_id_2: str,
        limit: Optional[int] = None,
        offset: int = 0
    ) -> List[Message]:
        """
        Retrieve all messages between two users.

        Filters messages exchanged between two specific users and sorts
        chronologically (oldest first) for chat view.

        Args:
            user_id_1 (str): UUID of first user
            user_id_2 (str): UUID of second user
            limit (Optional[int]): Maximum number of messages to return
            offset (int): Number of messages to skip (for pagination)

        Returns:
            List[Message]: List of messages sorted oldest first

        Example:
            >>> conversation = storage.get_conversation(user1_id, user2_id)
        """
        # TODO: Implement conversation retrieval
        # - Filter: (sender==user1 AND receiver==user2) OR (sender==user2 AND receiver==user1)
        # - Sort by timestamp ascending
        # - Apply offset and limit
        # - Return filtered list
        pass

    def clear_all(self) -> None:
        """
        Clear all data from storage.

        Useful for testing and resetting application state.

        Returns:
            None

        Example:
            >>> storage.clear_all()
        """
        # TODO: Implement storage clearing
        # - Clear self.users
        # - Clear self.messages
        # - Clear self.username_index
        # - Log clearing action
        pass


# Singleton instance for application-wide use
storage = InMemoryStorage()
