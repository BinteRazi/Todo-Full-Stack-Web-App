// frontend/src/types/tag.ts
export interface Tag {
  id: string;
  name: string;
  color: string;
  user_id: string;
}

export interface TagCreate {
  name: string;
  color?: string;
}