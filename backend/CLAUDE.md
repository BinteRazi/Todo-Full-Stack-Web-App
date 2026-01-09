# CLAUDE.md - Backend Documentation

## Backend: Python FastAPI Application with SQLModel

This directory contains the backend implementation of the multi-user todo application with AI capabilities.

## Tech Stack

- **Framework**: Python FastAPI
- **ORM**: SQLModel
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: JWT token validation middleware
- **AI Integration**: Qwen API for natural language processing

## Key Components

- RESTful API endpoints for task management
- User authentication and JWT validation middleware
- Database models and relationships
- AI sub-agent integration with tool calling
- Task scheduling for recurring tasks and reminders

## Architecture

The backend follows FastAPI best practices with proper dependency injection, middleware for authentication, and SQLModel for database operations. All endpoints require valid JWT tokens for access.

## Environment Variables

- `DATABASE_URL`: Neon PostgreSQL connection string
- `BETTER_AUTH_SECRET`: Shared secret for JWT validation
- `QWEN_API_KEY`: API key for Qwen integration

## Development Setup

1. Navigate to this directory
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment
4. Install dependencies: `pip install -r requirements.txt`
5. Run the application: `uvicorn main:app --reload`

## Key Features Implementation

- Secure API endpoints with JWT authentication
- Proper data validation and error handling
- SQLModel database models and relationships
- AI sub-agent integration for natural language processing
- Task management with priorities, tags, due dates, and recurrence
- User isolation for data security