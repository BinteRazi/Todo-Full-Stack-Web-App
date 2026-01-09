from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from pydantic import BaseModel
from typing import Dict, Any, List
import os
import uuid

from ..models.user import User
from ..models.ai_interaction import AIInteraction, AIInteractionCreate
from ..services.auth import get_current_user
from ..database.session import get_session

router = APIRouter()

class AIChatRequest(BaseModel):
    message: str

class AIChatResponse(BaseModel):
    response: str
    action_performed: str | None = None
    task_ids_affected: List[str] | None = []

@router.post("/ai/chat", response_model=AIChatResponse)
def ai_chat(
    chat_request: AIChatRequest,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    # In a real implementation, this would call the Qwen API
    # For now, we'll return a mock response
    message = chat_request.message.lower()

    # Mock responses based on message content
    if "hello" in message or "hi" in message:
        response = "Hello! I'm your AI assistant for task management. How can I help you today?"
        action = None
    elif "create" in message and "task" in message:
        response = f"I've created a task based on your request: '{chat_request.message}'"
        action = "task_created"
        # In a real implementation, we would create the task via API
    elif "show" in message and ("overdue" in message or "late" in message):
        response = "Here are your overdue tasks: [list of overdue tasks would appear here]"
        action = "show_overdue_tasks"
    elif "complete" in message or "done" in message:
        response = "I've marked the task as complete."
        action = "task_completed"
    else:
        response = f"I understand you said: '{chat_request.message}'. I can help you manage tasks. Try asking me to create, update, or check your tasks."
        action = None

    # Create an AI interaction record
    ai_interaction = AIInteractionCreate(
        user_id=current_user.id,
        query=chat_request.message,
        response=response,
        task_ids_affected=[]
    )

    db_interaction = AIInteraction.model_validate(ai_interaction)
    session.add(db_interaction)
    session.commit()

    return AIChatResponse(
        response=response,
        action_performed=action,
        task_ids_affected=[]
    )