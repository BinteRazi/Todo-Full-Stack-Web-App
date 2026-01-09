from sqlmodel import SQLModel, Field, Relationship
import uuid
from typing import TYPE_CHECKING
from .task_tag_link import TaskTagLink

if TYPE_CHECKING:
    from .task import Task
    from .user import User


class TagBase(SQLModel):
    name: str
    color: str = Field(default="#6366f1")  # Default indigo color
    user_id: uuid.UUID = Field(foreign_key="user.id")


class Tag(TagBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)

    # Relationships
    user: "User" = Relationship(back_populates="tags")
    tasks: list["Task"] = Relationship(back_populates="tags", link_model=TaskTagLink)


class TagRead(TagBase):
    id: uuid.UUID


class TagCreate(TagBase):
    pass


class TagUpdate(SQLModel):
    name: str | None = None
    color: str | None = None