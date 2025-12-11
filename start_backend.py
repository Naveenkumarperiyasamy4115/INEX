import subprocess
import sys
import os

# Change to backend directory (prefer workspace-local ai_expense_tracker/backend)
script_dir = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.join(script_dir, "ai_expense_tracker", "backend")
if not os.path.isdir(backend_dir):
    print(f"Backend directory not found at {backend_dir!r}, falling back to the script directory")
    backend_dir = script_dir
os.chdir(backend_dir)

print("Starting AI Expense Tracker Backend Server...")
print(f"Working directory: {os.getcwd()}")

try:
    # Run the FastAPI server on port 8006
    subprocess.run([sys.executable, "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8006"], check=True)
except KeyboardInterrupt:
    print("\nServer stopped by user")
except Exception as e:
    print(f"Error starting server: {e}")
    input("Press Enter to exit...")