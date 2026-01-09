from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
import uuid
from typing import TYPE_CHECKING
from enum import Enum
from .task_tag_link import TaskTagLink

if TYPE_CHECKING:
    from .user import User
    from .tag import Tag


class PriorityEnum(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class RecurrencePatternEnum(str, Enum):
    daily = "daily"
    weekly = "weekly"
    monthly = "monthly"
    yearly = "yearly"


class TaskBase(SQLModel):
    title: str
    description: str | None = None
    priority: PriorityEnum = Field(default=PriorityEnum.medium)
    due_date: datetime | None = None
    completed: bool = Field(default=False)
    completed_at: datetime | None = None
    recurrence_pattern: RecurrencePatternEnum | None = None
    user_id: uuid.UUID = Field(foreign_key="user.id")


class Task(TaskBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    user: "User" = Relationship(back_populates="tasks")
    tags: list["Tag"] = Relationship(back_populates="tasks", link_model=TaskTagLink)


class TaskRead(TaskBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime
    completed_at: datetime | None = None


class TaskCreate(TaskBase):
    tag_names: list[str] | None = []


class TaskUpdate(SQLModel):
    title: str | None = None
    description: str | None = None
    priority: PriorityEnum | None = None
    due_date: datetime | None = None
    completed: bool | None = None
    recurrence_pattern: RecurrencePatternEnum | None = None
    tag_names: list[str] | None = []