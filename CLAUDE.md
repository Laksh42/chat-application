Project Scope: Build a minimal viable product (MVP) backend application in Python during a 60-minute interview. The project is a simple CRUD API using only in-memory storage (no external database). The goal is to implement a functioning backend with a few endpoints (for example, managing a simple resource like “items” or “tasks”) entirely in-memory, demonstrating clean code and best practices within the time limit.

Global Best Practices: All code should be clean, modular, and idiomatic (Pythonic). Adhere to official style guides (e.g. PEP 8 for naming and formatting) to ensure readability. Key guidelines include:
* Use descriptive naming conventions consistently (snake_case for functions/variables, PascalCase for classes). Include type hints on all function signatures for clarity and self-documentation.
* Write docstrings for all public classes, functions, and modules to explain their purpose and usage. This makes the code easier to understand and maintain.
* Use Python’s built-in logging module for diagnostics instead of print statements. Include debug logs during development, but configure or remove excessive debug output before final deployment. (Using logger.debug allows leaving debug statements in code without cluttering output unless debug-level logging is enabled.)
* Write code with testing in mind: keep functions small and focused, avoid side effects, and separate concerns so that components can be unit tested in isolation. Plan for both typical scenarios and edge cases when writing logic.

Boilerplate Generation Rules: The initial code generation (scaffolding) will create the basic project structure and boilerplate code without implementing the business logic. Follow these guidelines for the scaffold:
* Project structure: Organize code into clear modules: e.g. a main application entry-point, a router/controller module for each set of endpoints, a service module for business logic, a schemas module for data models (request/response schemas), and a utils module for any helper functions. This layered approach (controller → service → data) ensures separation of concerns and easier maintenance.
* Generate empty classes or functions with proper definitions and docstrings only (no actual logic initially). Each function/method docstring should explain what it will do, the purpose of parameters, and the intended return value or behavior. This acts as guided documentation for what needs to be implemented.
* Include a basic health-check endpoint in the router (e.g. GET /health returning a simple status) to verify that the app runs. Also include any initialization code (if needed) to start the application (for example, creating an FastAPI or Flask app instance and including routers).
* Ensure the boilerplate is PEP8-compliant (proper indentation, line lengths, etc.) and uses type hints. The scaffold should be runnable (so the interviewee can execute the app and hit the health endpoint) but other endpoints will initially just contain placeholder pass statements or simple returns.

Boilerplate code template (to refer only)

Function/Method Documentation Template
def function_name(param1: Type1, param2: Type2) -> ReturnType:
    """
    Brief description of what the function does.
    
    Args:
        param1 (Type1): Description of param1
        param2 (Type2): Description of param2
    
    Returns:
        ReturnType: Description of return value
    
    Raises:
        ExceptionType: When this exception occurs
    
    Example:
        >>> function_name(value1, value2)
        expected_output
    """
    # TODO: Implement logic
    pass

Class Documentation Template
class ClassName:
    """
    Brief description of the class purpose.
    
    This class manages/handles/provides [functionality description].
    It maintains [state description if applicable].
    
    Attributes:
        attribute1 (Type): Description of attribute1
        attribute2 (Type): Description of attribute2
    
    Example:
        >>> obj = ClassName()
        >>> obj.method()
        expected_output
    """
    
    def __init__(self, param: Type):
        """
        Initialize the ClassName with necessary dependencies.
        
        Args:
            param (Type): Description of initialization parameter
        """
        # TODO: Initialize attributes
        pass

API Endpoint Documentation
@router.post("/endpoint", response_model=ResponseModel, status_code=201)
async def endpoint_name(request: RequestModel):
    """
    Brief description of endpoint functionality.
    
    This endpoint handles [specific operation] by:
    1. Validating input data
    2. Processing business logic
    3. Returning structured response
    
    Args:
        request (RequestModel): Description of request structure
    
    Returns:
        ResponseModel: Description of response structure
    
    Raises:
        HTTPException(400): When validation fails
        HTTPException(404): When resource not found
        HTTPException(409): When conflict occurs
    
    Example Request:
        POST /endpoint
        {
            "field1": "value1",
            "field2": "value2"
        }
    
    Example Response:
        {
            "id": "generated_id",
            "field1": "value1",
            "status": "success"
        }
    """
    # TODO: Implement endpoint logic
    pass


In-Memory Data Constraint: The application must not use any external database or file storage. Use in-memory data structures (such as Python dictionaries or lists) to save and manipulate data at runtime. For example, you might maintain a global dictionary or list to hold created objects. Design the code so that this in-memory store is abstracted behind a service or repository class – this makes it easier to swap out later, and keeps the rest of the code unaware of the storage details. Remember that data will not persist between runs (which is fine for this prototype). If any external dependency is needed (e.g., an API call or a library), consider mocking or stubbing it out so the focus remains on the in-memory CRUD logic.


Test Case Instructions: Plan for comprehensive unit testing of the application. Use pytest to write tests for each module and component:
* Cover both success paths (expected use cases) and failure paths (error conditions, bad inputs) for each feature. For example, if implementing a CRUD for “items,” tests should include creating an item successfully, trying to create with invalid data (expecting a 400 validation error), retrieving existing items, retrieving a non-existent item (expect 404), updating, deleting, etc. Ensuring tests cover edge cases (boundary values, empty inputs, etc.) is important.
* Use fixture data or stub classes to simulate external interactions if any. Since storage is in-memory, this might just mean setting up fresh in-memory data before each test. Mocking can be used for parts of the code that might have side effects or external calls (though in this project most logic will be self-contained).
* Aim for clarity and brevity in tests: each test should focus on one scenario or behavior. Use descriptive test function names (e.g. test_create_item_success, test_create_item_missing_name) and assert expected outputs or exceptions.
* The testing phase can be one of the final parts of the interview, but it’s good to write tests incrementally after implementing each feature (to catch bugs early). All tests should pass before finishing.


Test Case Quality Checklist
* [ ] Tests are independent (can run in any order)
* [ ] Clear test names describe what is being tested
* [ ] Use Arrange-Act-Assert pattern
* [ ] Mock external dependencies
* [ ] Test both success and failure paths
* [ ] Verify HTTP status codes
* [ ] Validate response schemas


Refactoring Checklist
* [ ] Extract repeated code into functions
* [ ] Remove unused imports and variables
* [ ] Simplify complex conditionals
* [ ] Use constants for magic numbers/strings
* [ ] Apply DRY (Don't Repeat Yourself) principle
* [ ] Improve variable/function naming
* [ ] Add missing type hints
* [ ] Split large functions into smaller ones


Project-Level Changes Guidelines
When Making Structural Changes:
1. Document the Why: Explain reason for architectural changes
2. Update All References: Ensure imports and dependencies updated
3. Test Thoroughly: Run full test suite after structural changes
4. Update Documentation: Reflect changes in README and docstrings

Phase-Wise Implementation Plan: The development should be broken into clear phases, each building on the previous. This helps manage time and ensure a working product at each step. A suggested breakdown:


## DETAILED IMPLEMENTATION PLAN

Now that the boilerplate structure is in place, follow this phase-wise plan to implement the chat messaging service. Each phase builds on the previous one and includes specific tasks with estimated time allocations.

---

### PHASE 1: Storage Layer Implementation (10 minutes)

**Goal**: Implement all in-memory storage operations.

**File**: `app/storage/memory.py`

**Tasks**:
1. Implement `add_user()` method
   - Add user to `self.users` dict
   - Add username to `self.username_index`
   - Add logging statement

2. Implement `get_user_by_id()` method
   - Return `self.users.get(user_id)`

3. Implement `get_user_by_username()` method
   - Get user_id from `self.username_index`
   - Return user from `self.users`

4. Implement `username_exists()` method
   - Check if username in `self.username_index`

5. Implement `get_all_users()` method
   - Return `list(self.users.values())`

6. Implement `add_message()` method
   - Append message to `self.messages`
   - Add logging statement

7. Implement `get_message_by_id()` method
   - Iterate through `self.messages`
   - Return message if ID matches

8. Implement `get_messages_for_user()` method
   - Filter: `sender_id == user_id OR receiver_id == user_id`
   - Sort by timestamp descending
   - Apply limit and offset

9. Implement `get_conversation()` method
   - Filter: messages between two users (bidirectional)
   - Sort by timestamp ascending
   - Apply limit and offset

10. Implement `clear_all()` method
    - Clear all three data structures
    - Add logging

**Testing**: After this phase, you can test storage directly in Python console.

---

### PHASE 2: Utility Functions Implementation (5 minutes)

**Goal**: Implement validation helper functions.

**File**: `app/utils/validators.py`

**Tasks**:
1. Implement `is_valid_uuid()`
   - Try to create `uuid.UUID(uuid_string)`
   - Return True if successful, False if ValueError

2. Implement `validate_uuid_or_raise()`
   - Call `is_valid_uuid()`
   - Raise ValueError with custom message if invalid

3. Implement `validate_username_format()`
   - Use regex: `^[a-zA-Z0-9_]{3,20}$`
   - Return bool

4. Implement `validate_message_content()`
   - Strip content
   - Check if empty or > 1000 chars
   - Return tuple (bool, error_message)

5. Implement `sanitize_content()`
   - Return `content.strip()`

6. Implement `generate_uuid()`
   - Return `str(uuid.uuid4())`

**Testing**: Write simple unit tests for validators.

---

### PHASE 3: User Service Implementation (10 minutes)

**Goal**: Implement user management business logic.

**File**: `app/services/user_service.py`

**Tasks**:
1. Implement `create_user()`
   - Check username existence using `storage.username_exists()`
   - Raise ValueError if exists
   - Generate UUID using `str(uuid.uuid4())`
   - Get timestamp using `datetime.utcnow()`
   - Create User object
   - Store using `storage.add_user()`
   - Return UserResponse

2. Implement `get_user_by_id()`
   - Get user from storage
   - Raise ValueError if not found
   - Convert to UserResponse

3. Implement `get_all_users()`
   - Get all users from storage
   - Convert to list of UserResponse
   - Return UsersListResponse

4. Implement `validate_user_exists()`
   - Get user from storage
   - Return bool

5. Implement `get_user_by_username()`
   - Get user from storage
   - Raise ValueError if not found
   - Return UserResponse

**Testing**: Write unit tests for each method (test both success and failure cases).

---

### PHASE 4: Message Service Implementation (12 minutes)

**Goal**: Implement message management business logic.

**File**: `app/services/message_service.py`

**Tasks**:
1. Implement `send_message()`
   - Validate sender exists using `user_service.validate_user_exists()`
   - Raise ValueError("Sender user not found") if not found
   - Validate receiver exists
   - Raise ValueError("Receiver user not found") if not found
   - Generate message ID using `str(uuid.uuid4())`
   - Get timestamp using `datetime.utcnow()`
   - Create Message object with `is_read=False`
   - Store using `storage.add_message()`
   - Return MessageResponse

2. Implement `get_messages_for_user()`
   - Validate user exists
   - Raise ValueError("User not found") if not found
   - Get messages from storage
   - Convert to list of MessageResponse
   - Return MessagesListResponse

3. Implement `get_conversation()`
   - Validate both users exist
   - Raise appropriate ValueError if not found
   - Get conversation from storage
   - Convert to list of MessageResponse
   - Create participants dict
   - Return ConversationResponse

4. Implement `mark_message_as_read()` (OPTIONAL)
   - Get message from storage
   - Update is_read flag
   - Return MessageResponse

5. Implement `get_message_by_id()` (OPTIONAL)
   - Get message from storage
   - Return MessageResponse

**Testing**: Write unit tests for each method.

---

### PHASE 5: User Router Implementation (8 minutes)

**Goal**: Connect user endpoints to service layer.

**File**: `app/routers/users.py`

**Tasks**:
1. Implement `create_user()` endpoint
   - Try to call `user_service.create_user(user_data)`
   - Catch ValueError for duplicate username
   - Raise HTTPException(409, detail="Username already taken")
   - Return created user
   - Log operation

2. Implement `list_users()` endpoint
   - Call `user_service.get_all_users()`
   - Return response

3. Implement `get_user()` endpoint
   - Optionally validate UUID format
   - Try to call `user_service.get_user_by_id(user_id)`
   - Catch ValueError for not found
   - Raise HTTPException(404, detail="User not found")
   - Return user

**Testing**: Test endpoints using FastAPI TestClient or curl.

---

### PHASE 6: Message Router Implementation (10 minutes)

**Goal**: Connect message endpoints to service layer.

**File**: `app/routers/messages.py`

**Tasks**:
1. Implement `send_message()` endpoint
   - Try to call `message_service.send_message(message_data)`
   - Catch ValueError for user not found or invalid content
   - Check error message to determine appropriate status code
   - Raise HTTPException(404) for user not found
   - Raise HTTPException(400) for invalid content
   - Return created message

2. Implement `get_user_messages()` endpoint
   - Optionally validate UUID format
   - Try to call `message_service.get_messages_for_user()`
   - Catch ValueError for user not found
   - Raise HTTPException(404, detail="User not found")
   - Return messages list

3. Implement `get_conversation()` endpoint
   - Optionally validate both UUID formats
   - Try to call `message_service.get_conversation()`
   - Catch ValueError for users not found
   - Raise appropriate HTTPException(404)
   - Return conversation response

**Testing**: Test endpoints using FastAPI TestClient or curl.

---

### PHASE 7: End-to-End Testing (15 minutes)

**Goal**: Implement comprehensive tests and verify all functionality.

**Files**: `tests/test_users.py`, `tests/test_messages.py`, `tests/conftest.py`

**Tasks**:
1. Implement pytest fixtures in `conftest.py`
   - `client` fixture with TestClient
   - `clear_storage` fixture (autouse)
   - `sample_user_data` fixture
   - `sample_message_data` fixture
   - `create_test_users` fixture

2. Implement user tests (`test_users.py`)
   - Test successful user creation
   - Test duplicate username (409)
   - Test invalid username formats (400)
   - Test listing users
   - Test getting user by ID

3. Implement message tests (`test_messages.py`)
   - Test successful message sending
   - Test invalid sender/receiver (404)
   - Test empty/invalid content (400)
   - Test retrieving user messages
   - Test retrieving conversation
   - Test message sorting

4. Run full test suite
   ```bash
   pytest -v
   ```

5. Ensure all tests pass

**Success Criteria**: All tests pass with 100% coverage of implemented functionality.

---

### PHASE 8: Manual Testing & Documentation (10 minutes)

**Goal**: Test API manually and ensure documentation is accurate.

**Tasks**:
1. Start the server
   ```bash
   python3 app/main.py
   ```

2. Test health endpoint
   ```bash
   curl http://localhost:8000/health
   ```

3. Test complete user flow
   - Create user Alice
   - Create user Bob
   - List all users
   - Get user by ID

4. Test complete messaging flow
   - Alice sends message to Bob
   - Bob sends message to Alice
   - Get Alice's inbox
   - Get Bob's inbox
   - Get conversation between Alice and Bob

5. Test error cases
   - Try to create duplicate user
   - Try to send message with invalid user ID
   - Try to send empty message

6. Verify Swagger documentation
   - Visit http://localhost:8000/docs
   - Test endpoints through Swagger UI
   - Verify all examples are correct

7. Update README if needed

**Success Criteria**: All manual tests pass, documentation is accurate and helpful.

---

### PHASE 9: Polish & Refactoring (10 minutes)

**Goal**: Clean up code, improve error handling, and add final touches.

**Tasks**:
1. Review all error messages for clarity
2. Ensure consistent error response format
3. Add any missing logging statements
4. Check for code duplication (DRY principle)
5. Verify all type hints are correct
6. Run code formatter (black, if available)
   ```bash
   black app/ tests/
   ```
7. Check for unused imports
8. Verify all docstrings are accurate
9. Test one more time end-to-end

**Refactoring Checklist** (from earlier):
- [ ] Extract repeated code into functions
- [ ] Remove unused imports and variables
- [ ] Simplify complex conditionals
- [ ] Use constants for magic numbers/strings
- [ ] Apply DRY principle
- [ ] Improve variable/function naming
- [ ] Add missing type hints
- [ ] Split large functions into smaller ones

---

## TIME ALLOCATION SUMMARY

| Phase | Description | Time | Cumulative |
|-------|-------------|------|------------|
| 1 | Storage Layer | 10 min | 10 min |
| 2 | Utilities | 5 min | 15 min |
| 3 | User Service | 10 min | 25 min |
| 4 | Message Service | 12 min | 37 min |
| 5 | User Router | 8 min | 45 min |
| 6 | Message Router | 10 min | 55 min |
| 7 | E2E Testing | 15 min | 70 min |
| 8 | Manual Testing | 10 min | 80 min |
| 9 | Polish | 10 min | 90 min |

**Total: 90 minutes** (60 min implementation + 30 min testing/polish)

---

## DEBUGGING TIPS

### Common Issues and Solutions

1. **Import Errors**
   - Ensure you're in the project root directory
   - Check all `__init__.py` files exist
   - Verify imports use absolute paths (e.g., `from app.models.schemas import User`)

2. **Pydantic Validation Errors**
   - Check field validators are properly decorated
   - Ensure regex patterns are escaped correctly
   - Verify Field(...) syntax matches Pydantic v2

3. **Storage Issues**
   - Make sure storage singleton is imported correctly
   - Verify storage is cleared between tests
   - Check for reference vs. copy issues

4. **Sorting Issues**
   - Remember: inbox = newest first (descending)
   - Remember: conversation = oldest first (ascending)
   - Use `key=lambda x: x.timestamp` with `reverse=True/False`

5. **Test Failures**
   - Check if `clear_storage` fixture is working
   - Ensure tests are independent
   - Verify test data matches expected formats

---

## READY TO START

Your boilerplate structure is now complete! Follow the phases above sequentially:

1. ✅ **Boilerplate Created** - You are here
2. ⏳ **Phase 1**: Start with storage layer implementation
3. ⏳ **Phase 2-9**: Follow remaining phases

To begin implementation:
```bash
# Verify structure is correct
ls -R app/

# Install dependencies if not already done
pip3 install -r requirements.txt

# Open first file to implement
# Start with: app/storage/memory.py
```

Good luck! Remember to test after each phase to catch issues early.
