# Full-Stack Todo Application with AI Sub-Agent

A modern, full-stack todo application with AI-powered natural language task management.

## Features

- **User Authentication**: Secure login and registration with JWT tokens
- **Task Management**: Create, read, update, and delete tasks with intelligent features
- **Intelligent Features**:
  - Priorities (High/Medium/Low)
  - Tags for categorization
  - Due dates with overdue indicators
  - Recurring tasks (daily/weekly/monthly/yearly)
  - Search, filter, and sort capabilities
- **AI Sub-Agent**: Natural language processing for task management
- **Responsive Design**: Works on desktop and mobile devices

## Tech Stack

- **Frontend**: Next.js 16+, TypeScript, Tailwind CSS
- **Backend**: FastAPI, Python 3.13+
- **Database**: PostgreSQL (Neon Serverless)
- **Authentication**: Better Auth with JWT
- **AI Integration**: Qwen API for natural language processing
- **ORM**: SQLModel
- **Containerization**: Docker, Docker Compose

## Prerequisites

- Node.js 18+
- Python 3.13+
- Docker and Docker Compose
- A Qwen API key for AI functionality

## Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Environment Configuration

Copy the example environment file and update with your values:

```bash
cp .env.example .env
```

Update the following values in your `.env` file:

- `DATABASE_URL`: PostgreSQL connection string
- `BETTER_AUTH_SECRET`: A secure JWT secret (use a long, random string)
- `QWEN_API_KEY`: Your Qwen API key
- `NEXT_PUBLIC_API_URL`: URL of your backend API (e.g., http://localhost:8000)

### 3. Running with Docker Compose (Recommended)

```bash
docker-compose up --build
```

The application will be available at:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Database: localhost:5432

### 4. Running Locally (Alternative)

#### Backend Setup:

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn src.main:app --reload --port 8000
```

#### Frontend Setup:

```bash
cd frontend
npm install
npm run dev
```

## Usage

1. Visit the application at http://localhost:3000
2. Sign up for a new account or log in if you already have one
3. Create tasks using the UI or AI assistant
4. Use the AI assistant to manage tasks with natural language

### AI Assistant Examples

- "Create a task to buy groceries with high priority"
- "Show me all incomplete tasks"
- "Mark the meeting task as complete"
- "Set a recurring task for daily exercise"
- "Find tasks with the tag 'work'"

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login and get JWT token
- `GET /api/auth/me` - Get current user info

### Tasks
- `GET /api/users/{user_id}/tasks` - Get all tasks for a user
- `POST /api/users/{user_id}/tasks` - Create a new task
- `GET /api/users/{user_id}/tasks/{task_id}` - Get a specific task
- `PUT /api/users/{user_id}/tasks/{task_id}` - Update a task
- `DELETE /api/users/{user_id}/tasks/{task_id}` - Delete a task
- `PATCH /api/users/{user_id}/tasks/{task_id}/complete` - Mark task as complete/incomplete

### AI Chat
- `POST /api/ai/chat` - Send a message to the AI sub-agent

## Development

### Backend Development

The backend is built with FastAPI and SQLModel. Key directories:

- `backend/src/models/` - Database models
- `backend/src/services/` - Business logic
- `backend/src/api/` - API endpoints
- `backend/src/database/` - Database configuration

### Frontend Development

The frontend is built with Next.js and TypeScript. Key directories:

- `frontend/src/app/` - Next.js App Router pages
- `frontend/src/components/` - React components
- `frontend/src/services/` - API client and utilities
- `frontend/src/types/` - TypeScript type definitions

## Architecture

The application follows a monorepo structure with separate frontend and backend applications:

```
├── backend/              # FastAPI application
│   ├── src/
│   │   ├── models/       # SQLModel database models
│   │   ├── services/     # Business logic
│   │   └── api/          # API endpoints
│   └── requirements.txt
├── frontend/             # Next.js application
│   ├── src/
│   │   ├── app/          # Next.js pages
│   │   ├── components/   # React components
│   │   ├── services/     # API client
│   │   └── types/        # TypeScript types
│   └── package.json
├── docker-compose.yml    # Docker configuration
└── specs/                # Project specifications
```

## Security

- JWT-based authentication with secure token handling
- Passwords are hashed using bcrypt
- Input validation on both frontend and backend
- SQL injection prevention through ORM
- CSRF protection

## Testing

To run backend tests:

```bash
cd backend
python -m pytest
```

To run frontend tests:

```bash
cd frontend
npm test
```

## Deployment

For production deployment, update the environment variables with production values and ensure:

1. A production-ready PostgreSQL database is configured
2. A secure JWT secret is set
3. The Qwen API key is properly configured
4. CORS settings are restricted to your domain

## Troubleshooting

### Common Issues

1. **Database Connection Issues**
   - Ensure PostgreSQL is running
   - Verify your DATABASE_URL is correct
   - Run migrations if needed

2. **Authentication Issues**
   - Check that BETTER_AUTH_SECRET is the same in both frontend and backend
   - Ensure the JWT token is being sent in API requests

3. **AI Sub-Agent Not Working**
   - Verify QWEN_API_KEY is set correctly
   - Check that the Qwen API is accessible from your network

4. **Frontend Cannot Connect to Backend**
   - Ensure both services are running
   - Check that NEXT_PUBLIC_API_URL points to the correct backend address

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add some amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## License

[Specify your license here]