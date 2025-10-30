"""
Main FastAPI application entry point.

This module initializes the FastAPI application, configures logging,
includes routers, and provides a health check endpoint.
"""

from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware
import logging
from datetime import datetime

from app.routers import users, messages

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI application
app = FastAPI(
    title="Chat Messaging Service API",
    description="A lightweight REST API for one-on-one messaging",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

# Configure CORS (for development)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(users.router)
app.include_router(messages.router)

logger.info("FastAPI application initialized")


@app.get(
    "/health",
    status_code=status.HTTP_200_OK,
    tags=["health"],
    summary="Health check endpoint",
    response_description="API health status"
)
async def health_check() -> dict:
    """
    Health check endpoint to verify API is running.

    Returns basic status information including timestamp and service name.
    Useful for monitoring and load balancer health checks.

    Returns:
        dict: Health status with timestamp and service info

    Example Response:
        {
            "status": "healthy",
            "service": "chat-messaging-api",
            "timestamp": "2025-10-30T14:23:45.123456"
        }
    """
    return {
        "status": "healthy",
        "service": "chat-messaging-api",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get(
    "/",
    status_code=status.HTTP_200_OK,
    tags=["root"],
    summary="Root endpoint",
    response_description="API welcome message"
)
async def root() -> dict:
    """
    Root endpoint providing API information.

    Returns:
        dict: Welcome message and documentation links

    Example Response:
        {
            "message": "Welcome to Chat Messaging Service API",
            "docs": "/docs",
            "health": "/health"
        }
    """
    return {
        "message": "Welcome to Chat Messaging Service API",
        "docs": "/docs",
        "redoc": "/redoc",
        "health": "/health"
    }


@app.on_event("startup")
async def startup_event():
    """
    Application startup event handler.

    Performs initialization tasks when the application starts.
    Currently logs startup message; can be extended for:
    - Database connection setup
    - Cache initialization
    - Background task setup
    """
    logger.info("=" * 50)
    logger.info("Chat Messaging Service API Starting Up")
    logger.info("=" * 50)
    logger.info("Docs available at: http://localhost:8000/docs")
    logger.info("Health check at: http://localhost:8000/health")


@app.on_event("shutdown")
async def shutdown_event():
    """
    Application shutdown event handler.

    Performs cleanup tasks when the application shuts down.
    Currently logs shutdown message; can be extended for:
    - Database connection cleanup
    - Resource cleanup
    - Graceful shutdown of background tasks
    """
    logger.info("=" * 50)
    logger.info("Chat Messaging Service API Shutting Down")
    logger.info("=" * 50)


if __name__ == "__main__":
    import uvicorn
    import sys
    from pathlib import Path

    # Add project root to Python path
    project_root = Path(__file__).parent.parent
    sys.path.insert(0, str(project_root))

    # Run the application with uvicorn
    # Development configuration
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Enable auto-reload for development
        log_level="info"
    )
