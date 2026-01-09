from sqlmodel import SQLModel, Field
import uuid


class TaskTagLink(SQLModel, table=True):
    task_id: uuid.UUID = Field(foreign_key="task.id", primary_key=True)
    tag_id: uuid.UUID = Field(foreign_key="tag.id", primary_key=True)