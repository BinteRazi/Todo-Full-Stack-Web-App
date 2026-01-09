// frontend/src/services/api.ts
import axios from 'axios';

// Use a direct fetch-based approach for problematic requests to avoid Axios-specific issues
// Use relative paths so Next.js proxy can handle the requests
const API_BASE_URL = '';

// Generic API call function using fetch
const apiCall = async (endpoint: string, options: RequestInit = {}) => {
  // Use relative path so Next.js proxy can handle it
  const url = `${API_BASE_URL}${endpoint}`;

  const config: RequestInit = {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
  };

  // Add JWT token to requests if available
  const token = typeof window !== 'undefined' ? localStorage.getItem('access_token') : null;
  if (token) {
    (config.headers as Record<string, string>).Authorization = `Bearer ${token}`;
  }

  try {
    const response = await fetch(url, config);

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    // Handle network errors
    if (error instanceof TypeError && error.message.includes('fetch')) {
      throw new Error('Network error: Unable to connect to server. Please ensure the backend server is running.');
    }
    throw error;
  }
};

// Axios instance for non-problematic operations
const axiosInstance = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
});

// Authentication functions using fetch
export const authService = {
  async login(email: string, password: string) {
    const data = await apiCall('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    });

    // Store token in localStorage
    if (typeof window !== 'undefined') {
      localStorage.setItem('access_token', data.access_token);
    }

    return data;
  },

  async register(userData: { email: string; password: string; first_name?: string; last_name?: string }) {
    return await apiCall('/api/auth/register', {
      method: 'POST',
      body: JSON.stringify(userData),
    });
  },

  async logout() {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('access_token');
    }
  },

  async getCurrentUser() {
    return await apiCall('/api/auth/me');
  },
};

// Task functions using fetch
export const taskService = {
  async getAll(userId: string) {
    return await apiCall(`/api/users/${userId}/tasks`);
  },

  async getById(userId: string, taskId: string) {
    return await apiCall(`/api/users/${userId}/tasks/${taskId}`);
  },

  async create(userId: string, taskData: any) {
    return await apiCall(`/api/users/${userId}/tasks`, {
      method: 'POST',
      body: JSON.stringify(taskData),
    });
  },

  async update(userId: string, taskId: string, taskData: any) {
    return await apiCall(`/api/users/${userId}/tasks/${taskId}`, {
      method: 'PUT',
      body: JSON.stringify(taskData),
    });
  },

  async delete(userId: string, taskId: string) {
    return await apiCall(`/api/users/${userId}/tasks/${taskId}`, {
      method: 'DELETE',
    });
  },

  async toggleComplete(userId: string, taskId: string, completed: boolean) {
    return await apiCall(`/api/users/${userId}/tasks/${taskId}/complete`, {
      method: 'PATCH',
      body: JSON.stringify({ completed }),
    });
  },
};

// AI Chat functions using fetch
export const aiService = {
  async sendMessage(message: string) {
    return await apiCall('/api/ai/chat', {
      method: 'POST',
      body: JSON.stringify({ message }),
    });
  },
};

// Export axios instance for any remaining needs
export default axiosInstance;