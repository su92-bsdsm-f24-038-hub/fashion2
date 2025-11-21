@echo off
echo Starting Fashion AI System...
echo.

echo [1/2] Starting Backend Server...
start "Fashion AI Backend" /D "C:\Users\User\Desktop\fashion.ai" C:/Users/User/AppData/Local/Programs/Python/Python313/python.exe backend\main.py

echo [2/2] Starting Frontend Server...
timeout /t 3 >nul
start "Fashion AI Frontend" /D "C:\Users\User\Desktop\fashion.ai\frontend" npm start

echo.
echo ✅ Fashion AI System is starting up!
echo 🚀 Backend will be available at: http://localhost:8000
echo 🎨 Frontend will be available at: http://localhost:3000
echo 📚 API Documentation: http://localhost:8000/docs
echo.
echo Press any key to exit...
pause >nul