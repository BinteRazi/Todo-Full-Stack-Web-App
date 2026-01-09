# Quickstart Guide: Full-Stack Web Application with AI Sub-Agent

## Overview
This guide provides step-by-step instructions to get the full-stack todo application with AI sub-agent up and running on your local development environment.

## Prerequisites
- Node.js 18+ (for frontend development)
- Python 3.13+ (for backend development)
- Docker and Docker Compose (for containerized setup)
- Git
- A Qwen API key for AI sub-agent functionality
- A Neon PostgreSQL account for database

## Environment Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Install Backend Dependencies
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Install Frontend Dependencies
```bash
cd ../frontend
npm install
```

## Configuration

### 1. Environment Variables
Create `.env` files in both backend and frontend directories:

**Backend (.env):**
```env
DATABASE_URL=postgresql://username:password@localhost:5432/todo_app
BETTER_AUTH_SECRET=your-super-secret-jwt-key-here-make-it-long-and-random
BETTER_AUTH_URL=http://localhost:3000
QWEN_API_KEY=your-qwen-api-key-here
NEON_DATABASE_URL=your-neon-database-url
```

**Frontend (.env.local):**
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
NEXT_PUBLIC_BETTER_AUTH_DOMAIN=localhost
```

### 2. Database Setup
The application uses Neon Serverless PostgreSQL with SQLModel and Alembic for migrations.

To initialize the database:
```bash
cd backend
# Activate your virtual environment first
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Run database migrations
alembic upgrade head
```

## Running the Application

### Option 1: Using Docker Compose (Recommended)
```bash
# From the project root
docker-compose up --build
```

The application will be available at:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Database: localhost:5432 (if using local PostgreSQL)

### Option 2: Running Services Separately

**Backend:**
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
uvicorn src.main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend
npm run dev
```

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login and get JWT token
- `POST /api/auth/logout` - Logout
- `GET /api/auth/me` - Get current user info (requires auth)

### Tasks
- `GET /api/tasks` - Get all tasks for authenticated user
- `POST /api/tasks` - Create a new task
- `GET /api/tasks/{id}` - Get a specific task
- `PUT /api/tasks/{id}` - Update a task
- `DELETE /api/tasks/{id}` - Delete a task
- `PATCH /api/tasks/{id}/complete` - Mark task as complete/incomplete

### AI Chat
- `POST /api/ai/chat` - Send a message to the AI sub-agent

## Using the AI Sub-Agent

The AI sub-agent can understand natural language commands to manage your tasks. Examples:

- "Create a task to buy groceries with high priority"
- "Show me all incomplete tasks"
- "Mark the meeting task as complete"
- "Set a recurring task for daily exercise"
- "Find tasks with the tag 'work'"

## Development Commands

### Backend
```bash
# Run backend tests
cd backend
python -m pytest

# Run backend with auto-reload
uvicorn src.main:app --reload --port 8000

# Run database migrations
alembic revision --autogenerate -m "Migration message"
alembic upgrade head
```

### Frontend
```bash
# Run frontend development server
cd frontend
npm run dev

# Run frontend tests
npm run test

# Build for production
npm run build
```

## Troubleshooting

### Common Issues

1. **Database Connection Issues**
   - Ensure PostgreSQL is running
   - Verify your DATABASE_URL is correct
   - Run migrations: `alembic upgrade head`

2. **Authentication Issues**
   - Check that BETTER_AUTH_SECRET is the same in both frontend and backend
   - Ensure the JWT token is being sent in API requests

3. **AI Sub-Agent Not Working**
   - Verify QWEN_API_KEY is set correctly
   - Check that the Qwen API is accessible from your network

4. **Frontend Cannot Connect to Backend**
   - Ensure both services are running
   - Check that NEXT_PUBLIC_API_URL points to the correct backend address

### Useful Commands
```bash
# Check if services are running
docker-compose ps

# View service logs
docker-compose logs backend
docker-compose logs frontend

# Reset database (WARNING: This will delete all data)
docker-compose down -v
docker-compose up --build
```

## Next Steps
1. Explore the API documentation at `/docs` when running the backend
2. Customize the UI components in the `frontend/src/components` directory
3. Add new AI tools in the backend's AI service
4. Extend the data models in the `backend/src/models` directory