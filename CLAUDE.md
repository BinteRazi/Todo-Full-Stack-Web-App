# CLAUDE.md - Project Documentation

## Project: The Evolution of Todo - Phase II: Full-Stack Web Application with AI Sub-Agent

This repository contains the implementation of a sophisticated multi-user todo application with AI capabilities. The application is built as a monorepo with separate frontend and backend services.

## Architecture Overview

- **Frontend**: Next.js 16+ with TypeScript and Tailwind CSS
- **Backend**: Python FastAPI with SQLModel
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT
- **AI Sub-Agent**: Qwen API with structured tool calling

## Key Features

- Multi-user support with secure authentication
- All original CLI intelligent features (priorities, tags, recurring tasks, due dates, search/filter/sort, overdue reminders)
- Responsive web interface
- RESTful API with JWT-secured endpoints
- AI-powered natural language task management

## Setup Instructions

1. Clone the repository
2. Install dependencies for both frontend and backend
3. Set up environment variables (including BETTER_AUTH_SECRET and database connection)
4. Run database migrations
5. Start both services (or use docker-compose)

## Development Workflow

This project uses an agentic workflow with Qwen for implementation. All development should follow the specifications in the `/specs` directory.