@echo off
REM Start backend with FuNIE-GAN neural network enabled

echo ============================================================
echo Starting Underwater AI Backend with FuNIE-GAN
echo ============================================================
echo.

REM Set environment variables
set USE_NEURAL_NETWORK=true
set MODEL_PATH=funie-gan/FUnIE-GAN-master/PyTorch/models/funie_generator.pth

echo Configuration:
echo   USE_NEURAL_NETWORK=%USE_NEURAL_NETWORK%
echo   MODEL_PATH=%MODEL_PATH%
echo.

REM Activate virtual environment
call venv\Scripts\activate

REM Start backend
echo Starting FastAPI server...
python app.py

pause
