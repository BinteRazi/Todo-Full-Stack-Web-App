# Development Plan: Full-Stack Web Application with AI Sub-Agent

## Architecture Sketch
A high-level overview of the updated system architecture.
- Include a simple textual diagram (ASCII or Mermaid if supported) showing main components and their interactions.
- Highlight changes from CLI to full-stack (e.g., frontend, backend, DB, auth flow).

```
┌─────────────────┐    HTTP/HTTPS     ┌──────────────────┐
│   Frontend      │ ◄───────────────► │   Backend        │
│   (Next.js)     │                   │   (FastAPI)      │
└─────────────────┘                   └──────────────────┘
        │                                        │
        │         JWT Authentication             │
        └─────────────────►┌──────────────────┐◄────────┘
                          │ Authentication   │
                          │ (Better Auth)    │
                          └──────────────────┘
                                   │
                                   │ Database Queries
                                   ▼
                    ┌─────────────────────────┐
                    │   PostgreSQL (Neon)     │
                    │   - Users table         │
                    │   - Tasks table         │
                    │   - Tags table          │
                    │   - AI Interactions     │
                    └─────────────────────────┘
                                   ▲
                                   │
                    ┌─────────────────────────┐
                    │     Qwen API            │
                    │   (AI Sub-Agent)        │
                    └─────────────────────────┘
```

- Frontend: Next.js 16+ application with React components for task management and AI chat
- Backend: FastAPI server handling API requests, authentication, and business logic
- Authentication: Better Auth with JWT for secure user sessions
- Database: Neon Serverless PostgreSQL for persistent data storage
- AI Sub-Agent: Qwen API integration for natural language task management

## Section/Module Structure
Detailed breakdown of the monorepo structure and modules.
- List all planned files and directories under /frontend and /backend.
- Describe the responsibility of each module/file.

### Backend Structure (/backend)
- `/src/models/`
  - `user.py`: User data model with SQLModel
  - `task.py`: Task data model with SQLModel
  - `tag.py`: Tag data model with SQLModel
  - `ai_interaction.py`: AI interaction data model with SQLModel
- `/src/services/`
  - `auth.py`: Authentication service with JWT handling
  - `task_service.py`: Business logic for task operations
  - `user_service.py`: Business logic for user operations
  - `ai_agent_service.py`: Service for interacting with Qwen API
- `/src/api/`
  - `auth.py`: Authentication API endpoints
  - `tasks.py`: Task management API endpoints
  - `users.py`: User management API endpoints
  - `ai_chat.py`: AI chat API endpoints
- `/src/database/`
  - `session.py`: Database session management
- `main.py`: Application entry point

### Frontend Structure (/frontend)
- `/src/app/`
  - `layout.tsx`: Root layout component
  - `page.tsx`: Home page
  - `/login/page.tsx`: Login page
  - `/signup/page.tsx`: Signup page
  - `/tasks/page.tsx`: Task list page
  - `/tasks/[id]/page.tsx`: Individual task page
  - `/chat/page.tsx`: AI chat page
- `/src/components/`
  - `/TaskList/`: Component for displaying task lists
  - `/TaskForm/`: Component for creating/editing tasks
  - `/TaskItem/`: Component for displaying individual tasks
  - `/Auth/`: Authentication-related components
  - `/Chat/`: AI chat interface components
- `/src/services/`
  - `api.ts`: API client for backend communication
  - `auth.ts`: Authentication utilities
  - `task-utils.ts`: Task-related utility functions
- `/src/types/`
  - `user.ts`: TypeScript types for user data
  - `task.ts`: TypeScript types for task data
  - `tag.ts`: TypeScript types for tag data
- `/src/styles/`
  - `globals.css`: Global styles with Tailwind CSS

## Development Approach
Explain the overall strategy for this phase.
- Emphasize incremental building on CLI logic where possible (e.g., port task models).
- Order of implementation (e.g., backend DB + auth first, then API, then frontend, then sub-agent).
- Use of agentic workflow with Qwen for all code generation.

The development approach will follow an incremental, backend-first methodology:

1. **Foundation Setup**: Establish the monorepo structure with separate frontend and backend directories, configure shared environment variables, and set up Docker Compose for local development.

2. **Backend Development**: Implement the backend first with:
   - Database schema and models using SQLModel
   - Authentication system with Better Auth
   - Core API endpoints for task management
   - AI sub-agent integration with Qwen API

3. **Frontend Development**: Develop the frontend with:
   - Authentication flows (login/signup)
   - Task management UI components
   - AI chat interface
   - Responsive design with Tailwind CSS

4. **Integration & Testing**: Connect frontend to backend, implement end-to-end testing, and validate all features.

The approach emphasizes reusing existing CLI logic where applicable, particularly for task management business rules. All code will be generated using the Qwen agentic workflow following the spec → plan → tasks → implement sequence.

## Decisions Needing Documentation
List 6–10 key architectural or implementation decisions, including:
- Decision title
- Options considered
- Trade-offs
- Recommended choice with justification

### 1. Task Model Representation
- **Decision**: Use SQLModel for both database models and API request/response schemas
- **Options considered**: 
  - Separate Pydantic models for API and SQLModel for database
  - Pure Pydantic models with manual database mapping
- **Trade-offs**: Single model reduces code duplication but may require more complex validation logic
- **Recommended choice**: Single SQLModel class that inherits from SQLModel and uses Pydantic features
- **Justification**: Reduces maintenance overhead and ensures consistency between database and API representations

### 2. Date Handling Strategy
- **Decision**: Use datetime objects in backend models, convert to ISO string for API responses
- **Options considered**:
  - Unix timestamps
  - Custom string formats
- **Trade-offs**: Datetime objects provide rich functionality but require conversion for JSON serialization
- **Recommended choice**: Standard datetime objects internally, ISO 8601 strings for API
- **Justification**: Follows standard practices and provides rich date operations in Python

### 3. Frontend State Management
- **Decision**: Use React hooks (useState, useEffect, useContext) for state management with minimal external libraries
- **Options considered**:
  - Redux Toolkit
  - Zustand
  - Jotai
- **Trade-offs**: React hooks are built-in but may become complex for large applications
- **Recommended choice**: React Context API for global state (auth, user preferences), hooks for component state
- **Justification**: Sufficient for this application size and reduces bundle size

### 4. AI Sub-Agent Implementation
- **Decision**: Use Qwen API with structured function calling for task operations
- **Options considered**:
  - OpenAI GPT with function calling
  - Self-hosted models (Llama, etc.)
- **Trade-offs**: Qwen API provides reliable service but requires internet connection and API costs
- **Recommended choice**: Qwen API with defined tools that map directly to backend API endpoints
- **Justification**: Matches project requirements and provides reliable function calling capabilities

### 5. Error Handling Strategy
- **Decision**: Implement centralized error handling with user-friendly messages and proper logging
- **Options considered**:
  - Scattered error handling throughout components
  - Generic error handling without context
- **Trade-offs**: Centralized handling provides consistency but requires more initial setup
- **Recommended choice**: Centralized error boundaries, API error interceptors, and structured logging
- **Justification**: Improves user experience and simplifies debugging

### 6. Docker vs Local Setup Priority
- **Decision**: Prioritize docker-compose setup for consistency across environments while supporting local development
- **Options considered**:
  - Local setup only
  - Kubernetes from the start
- **Trade-offs**: Docker ensures consistency but adds complexity for development
- **Recommended choice**: Docker Compose for local development with clear local setup instructions as alternative
- **Justification**: Ensures consistent environments across team members and deployment

### 7. Authentication Flow
- **Decision**: Use Better Auth with JWT plugin for session management
- **Options considered**:
  - Custom JWT implementation
  - Auth0 or other third-party providers
- **Trade-offs**: Better Auth provides security but adds dependency
- **Recommended choice**: Better Auth with shared secret between frontend and backend
- **Justification**: Provides secure, well-tested authentication with JWT support

### 8. Database Migration Strategy
- **Decision**: Use SQLModel's integration with Alembic for database migrations
- **Options considered**:
  - Manual schema management
  - Alternative migration tools
- **Trade-offs**: Alembic adds complexity but provides robust migration capabilities
- **Recommended choice**: Alembic with SQLModel integration
- **Justification**: Standard for SQLAlchemy-based ORMs with proven reliability

## Quality Validation & Testing Strategy
Define how we will verify that all success criteria are met.
- Manual validation steps for auth, persistence, UI, and sub-agent.
- Regression checks for all intelligent features.
- Specific checks for JWT security and multi-user isolation.
- Edge case testing (e.g., invalid dates, unauthorized access).

### Manual Validation Steps
1. **Authentication Validation**:
   - Verify user can sign up with valid credentials
   - Verify user can log in with correct credentials
   - Verify JWT tokens are properly issued and validated
   - Verify unauthorized access attempts return 401

2. **Persistence Validation**:
   - Create tasks and verify they persist after page refresh
   - Update tasks and verify changes are saved
   - Delete tasks and verify they're removed from database
   - Verify data remains after application restart

3. **UI Validation**:
   - Test responsive design on different screen sizes
   - Verify all task properties display correctly (priority, tags, due dates)
   - Test all UI interactions (create, update, delete, mark complete)
   - Verify overdue task indicators work correctly

4. **Sub-Agent Validation**:
   - Test natural language commands: "Create a task to buy groceries"
   - Verify AI correctly interprets complex requests: "Create a weekly gym task on Tuesdays high priority"
   - Test "Show overdue tasks" command
   - Verify "Mark the meeting task complete" command works

### Regression Checks
- Search functionality works as expected
- Filter by priority/tag/status works correctly
- Sort by priority/title/creation works correctly
- Recurring tasks are properly created and managed
- Due date reminders work correctly
- All CLI-phase intelligent features function identically

### Security Validation
- Verify JWT tokens are validated on all protected endpoints
- Test multi-user isolation (users only see their own tasks)
- Verify password hashing is working correctly
- Test for SQL injection vulnerabilities
- Verify rate limiting is implemented

### Edge Case Testing
- Invalid date formats and past due dates
- Unauthorized access attempts to other users' tasks
- API rate limiting behavior
- Qwen API failure handling
- Database connection failure handling
- Large text inputs for task descriptions

## Technical Details
Any specific technical guidelines or patterns to follow during implementation.

- **Backend**:
  - Use FastAPI dependency injection for service management
  - Implement proper request/response validation with Pydantic
  - Follow RESTful API design principles
  - Use SQLModel for ORM with automatic schema generation
  - Implement JWT middleware for authentication
  - Use structured logging with appropriate log levels

- **Frontend**:
  - Use Next.js 16+ with App Router for routing
  - Implement TypeScript for type safety
  - Use Tailwind CSS for styling with consistent design system
  - Implement React Query for server state management
  - Use Zod for form validation
  - Follow accessibility best practices (WCAG compliance)

- **Database**:
  - Use Neon Serverless PostgreSQL with proper connection pooling
  - Implement proper indexing for frequently queried fields
  - Use UUIDs for primary keys
  - Implement proper foreign key constraints
  - Use database transactions for complex operations

- **Security**:
  - Implement CSRF protection
  - Use HTTPS for all communications
  - Implement proper input sanitization
  - Use bcrypt for password hashing
  - Implement proper session management

## Implementation Phases
Ordered phases of work with brief descriptions. Suggested phases:
1. Monorepo Setup & Config Files
2. Database Schema & Migrations with SQLModel
3. Backend Authentication & JWT Middleware
4. RESTful API Endpoints with User Isolation
5. Port CLI Task Logic to Backend Models
6. Frontend Setup & Auth Integration
7. Responsive UI Components for Task Management
8. AI Sub-Agent Integration (Chat UI + Qwen Tool Calling)
9. Full-System Polish, Error Handling & Docker-Compose
10. README Update & Final Validation

### Phase 1: Monorepo Setup & Config Files
- Set up project structure with /frontend and /backend directories
- Configure shared environment variables
- Set up Docker Compose for local development
- Initialize package.json and requirements.txt files
- Configure linting and formatting tools

### Phase 2: Database Schema & Migrations with SQLModel
- Define SQLModel data models for User, Task, Tag, and AIInteraction
- Set up Alembic for database migrations
- Create initial database schema
- Implement database session management
- Test database connectivity

### Phase 3: Backend Authentication & JWT Middleware
- Integrate Better Auth for user management
- Implement JWT token generation and validation
- Create authentication middleware
- Implement user registration and login endpoints
- Test authentication flow

### Phase 4: RESTful API Endpoints with User Isolation
- Create API endpoints for task CRUD operations
- Implement user isolation (users only access their own data)
- Add filtering, sorting, and search capabilities
- Implement proper error handling and validation
- Test all API endpoints

### Phase 5: Port CLI Task Logic to Backend Models
- Adapt existing CLI task logic for backend use
- Implement business rules for recurring tasks
- Implement due date and reminder logic
- Ensure all intelligent features work correctly
- Test task operations thoroughly

### Phase 6: Frontend Setup & Auth Integration
- Set up Next.js application with App Router
- Integrate authentication with Better Auth
- Create protected route handling
- Implement user session management
- Test frontend authentication flow

### Phase 7: Responsive UI Components for Task Management
- Create components for task listing and management
- Implement task creation and editing forms
- Add filtering, sorting, and search UI
- Implement responsive design with Tailwind CSS
- Test UI functionality across devices

### Phase 8: AI Sub-Agent Integration (Chat UI + Qwen Tool Calling)
- Create AI chat interface component
- Integrate with Qwen API for natural language processing
- Implement tool calling for task operations
- Test AI sub-agent functionality
- Handle AI API errors gracefully

### Phase 9: Full-System Polish, Error Handling & Docker-Compose
- Implement comprehensive error handling
- Add loading states and user feedback
- Optimize performance and fix UI issues
- Complete Docker Compose configuration
- Test full system integration

### Phase 10: README Update & Final Validation
- Update README with setup instructions
- Document API endpoints
- Create usage examples
- Perform final validation of all requirements
- Prepare for handoff to development team