# CLAUDE.md - Frontend Documentation

## Frontend: Next.js 16+ Application with TypeScript and Tailwind CSS

This directory contains the frontend implementation of the multi-user todo application with AI capabilities.

## Tech Stack

- **Framework**: Next.js 16+ with App Router
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Authentication**: Better Auth with JWT integration

## Key Components

- Responsive task list interface
- Task creation and editing forms
- AI sub-agent chat interface
- User authentication flows (sign up, login, logout)
- Task filtering, sorting, and search functionality

## Architecture

The frontend follows Next.js best practices with the App Router. Pages are organized under the `app` directory with appropriate route handlers. API calls to the backend are secured with JWT tokens obtained during authentication.

## Environment Variables

- `NEXT_PUBLIC_BETTER_AUTH_URL`: Better Auth URL
- `NEXT_PUBLIC_BETTER_AUTH_TOKEN`: Better Auth token

## Development Setup

1. Navigate to this directory
2. Install dependencies: `npm install`
3. Run development server: `npm run dev`

## Key Features Implementation

- User authentication and session management
- Task CRUD operations with proper error handling
- Real-time updates from AI sub-agent interactions
- Responsive UI that works across device sizes
- Proper state management for tasks and UI components