# Data Model: Full-Stack Web Application with AI Sub-Agent

## Overview
This document defines the data models for the full-stack web application with AI sub-agent. It details the entities, their attributes, relationships, and validation rules based on the feature specification.

## Entity Models

### User Entity
**Purpose**: Represents a registered user of the application

**Attributes**:
- `id`: UUID (Primary Key) - Unique identifier for the user
- `email`: String (Unique, Indexed) - User's email address for login
- `password_hash`: String - Securely hashed password
- `first_name`: String (Optional) - User's first name
- `last_name`: String (Optional) - User's last name
- `created_at`: DateTime - Timestamp when the user account was created
- `updated_at`: DateTime - Timestamp when the user account was last updated
- `is_active`: Boolean - Whether the account is active (default: true)
- `role`: String - User role (e.g., "standard", "admin") (default: "standard")

**Relationships**:
- One-to-Many: User → Task (user.tasks)
- One-to-Many: User → AIInteraction (user.ai_interactions)

**Validation Rules**:
- Email must be a valid email format
- Email must be unique across all users
- Password must meet minimum security requirements (8+ characters, mixed case, numbers, special chars)
- Role must be one of the predefined values

### Task Entity
**Purpose**: Represents a task in the todo application

**Attributes**:
- `id`: UUID (Primary Key) - Unique identifier for the task
- `title`: String (Required) - Title of the task
- `description`: Text (Optional) - Detailed description of the task
- `priority`: String - Priority level ("low", "medium", "high") (default: "medium")
- `due_date`: DateTime (Optional) - Date when the task is due
- `created_at`: DateTime - Timestamp when the task was created
- `updated_at`: DateTime - Timestamp when the task was last updated
- `completed`: Boolean - Whether the task is completed (default: false)
- `completed_at`: DateTime (Optional) - Timestamp when the task was marked complete
- `recurrence_pattern`: String (Optional) - Recurrence pattern ("daily", "weekly", "monthly", "yearly")
- `user_id`: UUID (Foreign Key) - ID of the user who owns this task

**Relationships**:
- Many-to-One: Task → User (task.user)
- Many-to-Many: Task ↔ Tag (through TaskTag junction table)

**Validation Rules**:
- Title must not be empty
- Priority must be one of the allowed values
- Due date must be in the future if provided
- User_id must reference an existing user

### Tag Entity
**Purpose**: Represents tags that can be applied to tasks for categorization

**Attributes**:
- `id`: UUID (Primary Key) - Unique identifier for the tag
- `name`: String (Required) - Name of the tag
- `color`: String - Color code for the tag display (default: random color)
- `user_id`: UUID (Foreign Key) - ID of the user who owns this tag

**Relationships**:
- Many-to-One: Tag → User (tag.user)
- Many-to-Many: Tag ↔ Task (through TaskTag junction table)

**Validation Rules**:
- Name must not be empty
- Name must be unique per user
- User_id must reference an existing user

### TaskTag Junction Entity
**Purpose**: Junction table for the many-to-many relationship between Task and Tag

**Attributes**:
- `task_id`: UUID (Foreign Key, Part of Primary Key) - ID of the task
- `tag_id`: UUID (Foreign Key, Part of Primary Key) - ID of the tag

**Relationships**:
- Many-to-One: TaskTag → Task (task_tag.task)
- Many-to-One: TaskTag → Tag (task_tag.tag)

**Validation Rules**:
- Both task_id and tag_id must reference existing records
- Combination of task_id and tag_id must be unique

### AIInteraction Entity
**Purpose**: Represents interactions with the AI sub-agent for audit and debugging

**Attributes**:
- `id`: UUID (Primary Key) - Unique identifier for the interaction
- `user_id`: UUID (Foreign Key) - ID of the user who initiated the interaction
- `query`: Text (Required) - The natural language query from the user
- `response`: Text (Required) - The AI's response to the query
- `timestamp`: DateTime - When the interaction occurred
- `task_ids_affected`: JSON (Optional) - List of task IDs affected by the interaction

**Relationships**:
- Many-to-One: AIInteraction → User (ai_interaction.user)

**Validation Rules**:
- Query must not be empty
- Response must not be empty
- User_id must reference an existing user

## Database Schema

```sql
-- Users table
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE,
    role VARCHAR(50) DEFAULT 'standard'
);

-- Tasks table
CREATE TABLE tasks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(255) NOT NULL,
    description TEXT,
    priority VARCHAR(20) DEFAULT 'medium',
    due_date TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    completed BOOLEAN DEFAULT FALSE,
    completed_at TIMESTAMP WITH TIME ZONE,
    recurrence_pattern VARCHAR(20),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE
);

-- Tags table
CREATE TABLE tags (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL,
    color VARCHAR(7) DEFAULT '#6366f1', -- Default indigo color
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE
);

-- Junction table for tasks and tags
CREATE TABLE task_tags (
    task_id UUID NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
    tag_id UUID NOT NULL REFERENCES tags(id) ON DELETE CASCADE,
    PRIMARY KEY (task_id, tag_id)
);

-- AI Interactions table
CREATE TABLE ai_interactions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    query TEXT NOT NULL,
    response TEXT NOT NULL,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    task_ids_affected JSONB
);

-- Indexes for performance
CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_due_date ON tasks(due_date);
CREATE INDEX idx_tasks_completed ON tasks(completed);
CREATE INDEX idx_tasks_priority ON tasks(priority);
CREATE INDEX idx_tags_user_id ON tags(user_id);
CREATE INDEX idx_ai_interactions_user_id ON ai_interactions(user_id);
CREATE INDEX idx_ai_interactions_timestamp ON ai_interactions(timestamp);
```

## State Transitions

### Task State Transitions
- **Created**: When a task is first added to the system
- **Updated**: When any attribute of the task is modified
- **Completed**: When the task is marked as complete (completed = true, completed_at set)
- **Reopened**: When a completed task is marked as incomplete again (completed = false, completed_at cleared)
- **Deleted**: When the task is removed from the system

### User State Transitions
- **Registered**: When a user first creates an account
- **Activated**: When a user account is activated (if activation is required)
- **Deactivated**: When a user account is deactivated
- **Deleted**: When a user account is removed from the system

## API Representation

### Task API Model
```json
{
  "id": "uuid-string",
  "title": "Task title",
  "description": "Task description",
  "priority": "high|medium|low",
  "due_date": "2023-12-31T10:00:00Z",
  "created_at": "2023-12-01T10:00:00Z",
  "updated_at": "2023-12-01T10:00:00Z",
  "completed": false,
  "completed_at": null,
  "recurrence_pattern": "daily|weekly|monthly|yearly",
  "user_id": "uuid-string",
  "tags": [
    {
      "id": "uuid-string",
      "name": "Tag name",
      "color": "#6366f1"
    }
  ]
}
```

### User API Model
```json
{
  "id": "uuid-string",
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "created_at": "2023-12-01T10:00:00Z",
  "updated_at": "2023-12-01T10:00:00Z",
  "is_active": true,
  "role": "standard"
}
```

## Validation Rules Summary

### User Validation
- Email format validation using regex
- Password strength validation (min 8 chars, upper, lower, number, special char)
- Unique email constraint
- Role value validation against allowed values

### Task Validation
- Title required and non-empty
- Priority value validation
- Due date must be in the future if provided
- Recurrence pattern validation
- User ownership validation

### Tag Validation
- Name required and non-empty
- Unique name per user
- User ownership validation

### AI Interaction Validation
- Query and response required and non-empty
- User reference validation
- Proper JSON format for task_ids_affected if provided