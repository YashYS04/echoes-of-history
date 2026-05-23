@echo off
echo Starting Echoes of History...

echo Starting Backend Server...
start "Echoes of History - Backend" cmd /k "cd backend && ..\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000"

echo Starting Frontend Server...
start "Echoes of History - Frontend" cmd /k "cd frontend && npm run dev -- -p 3001"

echo Both servers are starting up in separate windows!
echo - Frontend will be available at: http://localhost:3001
echo - Backend is running on: http://127.0.0.1:8000
pause
