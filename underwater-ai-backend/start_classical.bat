@echo off
REM Start backend with classical enhancement method (default)

echo ============================================================
echo Starting Underwater AI Backend with Classical Method
echo ============================================================
echo.

REM Set environment variables
set USE_NEURAL_NETWORK=false

echo Configuration:
echo   USE_NEURAL_NETWORK=%USE_NEURAL_NETWORK%
echo   Method: Classical (CLAHE + Color Correction)
echo.

REM Activate virtual environment
call venv\Scripts\activate

REM Start backend
echo Starting FastAPI server...
python app.py

pause
