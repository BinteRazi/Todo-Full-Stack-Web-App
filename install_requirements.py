import subprocess
import sys

# Install the required packages
result = subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                        cwd=r"C:\Users\anumr\OneDrive\Desktop\Full_Stack _Application\backend",
                        capture_output=True, text=True)

print("Return code:", result.returncode)
print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)