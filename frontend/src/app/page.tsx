// frontend/src/app/page.tsx
'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { User } from '../types/user';
import { authService } from '../services/api';

export default function HomePage() {
  const [currentUser, setCurrentUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchCurrentUser = async () => {
      try {
        const user = await authService.getCurrentUser();
        setCurrentUser(user);
      } catch (error: any) {
        // Handle 401 errors gracefully - this means the user is not authenticated
        if (error.response?.status === 401) {
          // User is not authenticated or token is invalid/expired, remove it from localStorage
          localStorage.removeItem('access_token');
          setCurrentUser(null);
        } else {
          console.error('Error fetching user:', error);
          // For other errors, also clear the token to avoid keeping an invalid one
          localStorage.removeItem('access_token');
          setCurrentUser(null);
        }
      } finally {
        setLoading(false);
      }
    };

    fetchCurrentUser();
  }, []);

  if (loading) {
    return <div className="flex justify-center items-center h-screen">Loading...</div>;
  }

  return (
    <div className="min-h-screen bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-3xl mx-auto">
        <div className="text-center">
          <h1 className="text-4xl font-extrabold text-gray-900 mb-6">
            Welcome to Your Todo Application
          </h1>
          
          {currentUser ? (
            <div className="bg-white shadow rounded-lg p-6">
              <h2 className="text-2xl font-bold text-gray-800 mb-2">
                Hello, {currentUser.first_name || currentUser.email}!
              </h2>
              <p className="text-gray-600 mb-6">
                Manage your tasks efficiently with our intelligent system.
              </p>
              
              <div className="space-y-4">
                <Link 
                  href="/tasks" 
                  className="inline-block w-full md:w-auto px-6 py-3 border border-transparent text-base font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700"
                >
                  View My Tasks
                </Link>
                
                <Link 
                  href="/chat" 
                  className="inline-block w-full md:w-auto px-6 py-3 border border-transparent text-base font-medium rounded-md shadow-sm text-white bg-purple-600 hover:bg-purple-700 ml-0 md:ml-4 mt-4 md:mt-0"
                >
                  AI Assistant
                </Link>
              </div>
            </div>
          ) : (
            <div className="bg-white shadow rounded-lg p-6">
              <p className="text-gray-600 mb-6">
                Please sign in to manage your tasks.
              </p>
              
              <div className="space-x-4">
                <Link 
                  href="/login" 
                  className="inline-block px-6 py-3 border border-transparent text-base font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700"
                >
                  Sign In
                </Link>
                
                <Link 
                  href="/signup" 
                  className="inline-block px-6 py-3 border border-gray-300 text-base font-medium rounded-md shadow-sm text-gray-700 bg-white hover:bg-gray-50"
                >
                  Sign Up
                </Link>
              </div>
            </div>
          )}
          
          <div className="mt-12 grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="bg-white p-6 rounded-lg shadow">
              <h3 className="text-lg font-medium text-gray-900">Smart Task Management</h3>
              <p className="mt-2 text-gray-600">
                Organize your tasks with priorities, tags, and due dates.
              </p>
            </div>
            
            <div className="bg-white p-6 rounded-lg shadow">
              <h3 className="text-lg font-medium text-gray-900">AI Assistant</h3>
              <p className="mt-2 text-gray-600">
                Natural language processing to manage tasks effortlessly.
              </p>
            </div>
            
            <div className="bg-white p-6 rounded-lg shadow">
              <h3 className="text-lg font-medium text-gray-900">Secure & Private</h3>
              <p className="mt-2 text-gray-600">
                Your data is protected with industry-standard security.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}