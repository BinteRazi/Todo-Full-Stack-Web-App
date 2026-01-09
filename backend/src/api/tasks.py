from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select, and_
from typing import List
from uuid import UUID

from ..models.user import User
from ..models.task import Task, TaskCreate, TaskRead, TaskUpdate
from ..models.tag import Tag, TagCreate
from ..services.auth import get_current_user
from ..database.session import get_session

router = APIRouter()

@router.get("/users/{user_id}/tasks", response_model=List[TaskRead])
def read_tasks(
    user_id: UUID,
    completed: bool = None,
    priority: str = None,
    tag: str = None,
    due_date_start: str = None,
    due_date_end: str = None,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    if current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access these tasks"
        )
    
    query = select(Task).where(Task.user_id == user_id)
    
    # Apply filters
    conditions = []
    if completed is not None:
        conditions.append(Task.completed == completed)
    if priority is not None:
        conditions.append(Task.priority == priority)
    if due_date_start is not None:
        from datetime import datetime
        start_date = datetime.fromisoformat(due_date_start.replace('Z', '+00:00'))
        conditions.append(Task.due_date >= start_date)
    if due_date_end is not None:
        from datetime import datetime
        end_date = datetime.fromisoformat(due_date_end.replace('Z', '+00:00'))
        conditions.append(Task.due_date <= end_date)
    
    if conditions:
        query = query.where(and_(*conditions))
    
    tasks = session.exec(query).all()
    
    # Filter by tag if specified
    if tag:
        tasks = [task for task in tasks if any(t.name == tag for t in task.tags)]
    
    return tasks


@router.post("/users/{user_id}/tasks", response_model=TaskRead)
def create_task(
    user_id: UUID,
    task: TaskCreate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    if current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to create tasks for this user"
        )
    
    # Create the task
    db_task = Task.model_validate(task)
    db_task.user_id = current_user.id
    
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    
    # Handle tags
    if task.tag_names:
        for tag_name in task.tag_names:
            # Find or create tag
            tag_stmt = select(Tag).where(
                Tag.name == tag_name,
                Tag.user_id == current_user.id
            )
            existing_tag = session.exec(tag_stmt).first()
            
            if not existing_tag:
                tag = Tag(name=tag_name, user_id=current_user.id)
                session.add(tag)
                session.flush()  # Get the ID without committing
                existing_tag = tag
            
            # Link task and tag
            from ..models.task import TaskTagLink
            task_tag_link = TaskTagLink(task_id=db_task.id, tag_id=existing_tag.id)
            session.add(task_tag_link)
        
        session.commit()
    
    # Refresh to get the tags
    db_task = session.get(Task, db_task.id)
    
    return db_task


@router.get("/users/{user_id}/tasks/{task_id}", response_model=TaskRead)
def read_task(
    user_id: UUID,
    task_id: UUID,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    if current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this task"
        )
    
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    if task.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this task"
        )
    
    return task


@router.put("/users/{user_id}/tasks/{task_id}", response_model=TaskRead)
def update_task(
    user_id: UUID,
    task_id: UUID,
    task_update: TaskUpdate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    if current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this task"
        )
    
    db_task = session.get(Task, task_id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    if db_task.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this task"
        )
    
    # Update task fields
    update_data = task_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_task, field, value)
    
    # Handle tag updates
    if task_update.tag_names is not None:
        # Remove existing tags
        from ..models.task import TaskTagLink
        existing_links = session.exec(
            select(TaskTagLink).where(TaskTagLink.task_id == task_id)
        ).all()
        for link in existing_links:
            session.delete(link)
        
        # Add new tags
        for tag_name in task_update.tag_names:
            # Find or create tag
            tag_stmt = select(Tag).where(
                Tag.name == tag_name,
                Tag.user_id == current_user.id
            )
            existing_tag = session.exec(tag_stmt).first()
            
            if not existing_tag:
                tag = Tag(name=tag_name, user_id=current_user.id)
                session.add(tag)
                session.flush()  # Get the ID without committing
                existing_tag = tag
            
            # Link task and tag
            task_tag_link = TaskTagLink(task_id=db_task.id, tag_id=existing_tag.id)
            session.add(task_tag_link)
    
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    
    return db_task


@router.delete("/users/{user_id}/tasks/{task_id}")
def delete_task(
    user_id: UUID,
    task_id: UUID,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    if current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this task"
        )
    
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    if task.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this task"
        )
    
    session.delete(task)
    session.commit()
    
    return {"message": "Task deleted successfully"}


@router.patch("/users/{user_id}/tasks/{task_id}/complete")
def update_task_completion(
    user_id: UUID,
    task_id: UUID,
    completed: bool,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    if current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this task"
        )
    
    db_task = session.get(Task, task_id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    if db_task.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this task"
        )
    
    db_task.completed = completed
    if completed:
        from datetime import datetime
        db_task.completed_at = datetime.utcnow()
    else:
        db_task.completed_at = None
    
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    
    return db_task