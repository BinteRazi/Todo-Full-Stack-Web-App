// frontend/src/types/task.ts
import { Tag } from './tag';

export interface Task {
  id: string;
  title: string;
  description?: string;
  priority: 'low' | 'medium' | 'high';
  due_date?: string;
  created_at: string;
  updated_at: string;
  completed: boolean;
  completed_at?: string;
  recurrence_pattern?: 'daily' | 'weekly' | 'monthly' | 'yearly';
  user_id: string;
  tags: Tag[];
}

export interface TaskCreate {
  title: string;
  description?: string;
  priority?: 'low' | 'medium' | 'high';
  due_date?: string;
  recurrence_pattern?: 'daily' | 'weekly' | 'monthly' | 'yearly';
  tag_names?: string[];
}

export interface TaskUpdate {
  title?: string;
  description?: string;
  priority?: 'low' | 'medium' | 'high';
  due_date?: string;
  completed?: boolean;
  recurrence_pattern?: 'daily' | 'weekly' | 'monthly' | 'yearly';
  tag_names?: string[];
}