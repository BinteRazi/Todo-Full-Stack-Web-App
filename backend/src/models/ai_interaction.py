from sqlmodel import SQLModel, Field
from datetime import datetime
import uuid
from typing import Dict, Any, List, Optional
from sqlalchemy import JSON


class AIInteractionBase(SQLModel):
    user_id: uuid.UUID = Field(foreign_key="user.id")
    query: str
    response: str
    task_ids_affected: Optional[List[uuid.UUID]] = Field(default=None, sa_type=JSON)


class AIInteraction(AIInteractionBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class AIInteractionRead(AIInteractionBase):
    id: uuid.UUID
    timestamp: datetime


class AIInteractionCreate(AIInteractionBase):
    pass