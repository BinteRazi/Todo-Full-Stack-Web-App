from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel
from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from .database.session import engine
from .api.auth import router as auth_router
from .api.tasks import router as tasks_router
from .api.users import router as users_router
from .api.ai_chat import router as ai_chat_router

# Lifespan context for startup/shutdown events
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: create database tables
    SQLModel.metadata.create_all(bind=engine)
    yield
    # Shutdown: any cleanup if needed
    print("Shutting down Todo API...")

# Create the FastAPI application with lifespan
app = FastAPI(title="Todo Application API", version="1.0.0", lifespan=lifespan)

# Configure CORS based on environment
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:3000")
ALLOWED_ORIGINS = [FRONTEND_URL]

# In development, you might want to allow more origins
if os.getenv("ENVIRONMENT") == "development":
    ALLOWED_ORIGINS.extend([
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:8000",
        "http://127.0.0.1:8000"
    ])

# Add CORS middleware with proper configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
    allow_headers=["*"],
    # Expose authorization header to frontend
    expose_headers=["Access-Control-Allow-Origin", "Authorization"],
)

# Include API routers
app.include_router(auth_router, prefix="/api", tags=["auth"])
app.include_router(tasks_router, prefix="/api", tags=["tasks"])
app.include_router(users_router, prefix="/api", tags=["users"])
app.include_router(ai_chat_router, prefix="/api", tags=["ai"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo Application API"}
