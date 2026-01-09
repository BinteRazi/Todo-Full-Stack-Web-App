import subprocess
import sys
import os

# Change to the backend directory
backend_dir = r"C:\Users\anumr\OneDrive\Desktop\Full_Stack _Application\backend"

# Install PyJWT specifically
result = subprocess.run([
    r"C:\Users\anumr\OneDrive\Desktop\Full_Stack _Application\backend\venv\Scripts\python.exe",
    "-m", "pip", "install", "PyJWT"
], cwd=backend_dir, capture_output=True, text=True)

print("PyJWT Installation - Return code:", result.returncode)
print("PyJWT Installation - STDOUT:", result.stdout)
print("PyJWT Installation - STDERR:", result.stderr)

# Install all requirements
result = subprocess.run([
    r"C:\Users\anumr\OneDrive\Desktop\Full_Stack _Application\backend\venv\Scripts\python.exe",
    "-m", "pip", "install", "-r", "requirements.txt"
], cwd=backend_dir, capture_output=True, text=True)

print("\nRequirements Installation - Return code:", result.returncode)
print("Requirements Installation - STDOUT:", result.stdout)
print("Requirements Installation - STDERR:", result.stderr)

# Test import
result = subprocess.run([
    r"C:\Users\anumr\OneDrive\Desktop\Full_Stack _Application\backend\venv\Scripts\python.exe",
    "-c", "import jwt; print('JWT imported successfully')"
], cwd=backend_dir, capture_output=True, text=True)

print("\nImport Test - Return code:", result.returncode)
print("Import Test - STDOUT:", result.stdout)
print("Import Test - STDERR:", result.stderr)