@echo off
echo ========================================
echo SMART PDF TOOL - START
echo ========================================

echo.
echo 1. Activating virtual environment...
call .venv\Scripts\activate

echo.
echo 2. Starting application...
python app.py

pause