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
        logger.debug(f"Attempting to add user: {user.username} with ID: {user.id}")
        
        # Validation check for duplicate user ID
        if user.id in self.users:
            logger.warning(f"User ID {user.id} already exists in storage. Overwriting.")
        
        # Validation check for duplicate username
        if user.username in self.username_index:
            logger.warning(f"Username '{user.username}' already exists in storage. Overwriting.")
        
        self.users[user.id] = user
        self.username_index[user.username] = user.id
        logger.info(f"Successfully added user: {user.username} with ID: {user.id}")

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
        logger.debug(f"Retrieving user by ID: {user_id}")
        user = self.users.get(user_id)
        
        if user is None:
            logger.debug(f"User not found with ID: {user_id}")
        else:
            logger.debug(f"Found user: {user.username} with ID: {user_id}")
        
        return user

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
        logger.debug(f"Retrieving user by username: {username}")
        user_id = self.username_index.get(username)
        
        if user_id:
            user = self.users.get(user_id)
            if user:
                logger.debug(f"Found user with username '{username}' (ID: {user_id})")
                return user
            else:
                logger.warning(f"Username index contains '{username}' but user not found in storage")
                return None
        
        logger.debug(f"User not found with username: {username}")
        return None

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
        exists = username in self.username_index
        logger.debug(f"Username existence check for '{username}': {exists}")
        return exists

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
        users_list = list(self.users.values())
        logger.debug(f"Retrieved all users. Total count: {len(users_list)}")
        
        if not users_list:
            logger.debug("No users found in storage")
        
        return users_list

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
        logger.debug(
            f"Attempting to add message ID: {message.id} from {message.sender_id} "
            f"to {message.receiver_id}"
        )
        
        # Validation check for duplicate message ID
        existing_message = next((msg for msg in self.messages if msg.id == message.id), None)
        if existing_message:
            logger.warning(f"Message ID {message.id} already exists in storage. Adding anyway.")
        
        self.messages.append(message)
        logger.info(
            f"Successfully added message ID: {message.id} from {message.sender_id} "
            f"to {message.receiver_id}"
        )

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
        logger.debug(f"Retrieving message by ID: {message_id}")
        
        for message in self.messages:
            if message.id == message_id:
                logger.debug(f"Found message ID: {message_id}")
                return message
        
        logger.debug(f"Message not found with ID: {message_id}")
        return None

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
        logger.debug(
            f"Retrieving messages for user: {user_id} (limit={limit}, offset={offset})"
        )
        
        # Filter messages where user is sender OR receiver
        filtered_messages = [
            msg for msg in self.messages
            if msg.sender_id == user_id or msg.receiver_id == user_id
        ]
        
        logger.debug(f"Found {len(filtered_messages)} messages for user {user_id} before sorting")
        
        # Sort by timestamp descending (newest first)
        sorted_messages = sorted(
            filtered_messages,
            key=lambda x: x.timestamp,
            reverse=True
        )
        
        # Apply offset and limit
        start = offset
        end = offset + limit if limit is not None else None
        result = sorted_messages[start:end]
        
        logger.debug(
            f"Returning {len(result)} messages for user {user_id} after pagination"
        )
        
        if not result:
            logger.debug(f"No messages found for user: {user_id}")
        
        return result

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
        logger.debug(
            f"Retrieving conversation between {user_id_1} and {user_id_2} "
            f"(limit={limit}, offset={offset})"
        )
        
        # Filter messages between two users (bidirectional)
        filtered_messages = [
            msg for msg in self.messages
            if (msg.sender_id == user_id_1 and msg.receiver_id == user_id_2) or
               (msg.sender_id == user_id_2 and msg.receiver_id == user_id_1)
        ]
        
        logger.debug(
            f"Found {len(filtered_messages)} messages in conversation before sorting"
        )
        
        # Sort by timestamp ascending (oldest first for chat view)
        sorted_messages = sorted(
            filtered_messages,
            key=lambda x: x.timestamp,
            reverse=False
        )
        
        # Apply offset and limit
        start = offset
        end = offset + limit if limit is not None else None
        result = sorted_messages[start:end]
        
        logger.debug(
            f"Returning {len(result)} messages in conversation after pagination"
        )
        
        if not result:
            logger.debug(f"No conversation found between {user_id_1} and {user_id_2}")
        
        return result

    def clear_all(self) -> None:
        """
        Clear all data from storage.

        Useful for testing and resetting application state.

        Returns:
            None

        Example:
            >>> storage.clear_all()
        """
        logger.debug("Attempting to clear all storage data")
        
        # Count data before clearing for logging
        user_count = len(self.users)
        message_count = len(self.messages)
        username_index_count = len(self.username_index)
        
        # Clear all data structures
        self.users.clear()
        self.messages.clear()
        self.username_index.clear()
        
        logger.info(
            f"Cleared all storage: {user_count} users, {message_count} messages, "
            f"{username_index_count} username mappings"
        )


# Singleton instance for application-wide use
storage = InMemoryStorage()
