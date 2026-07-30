@echo off
title AI Student Placement Prediction System

cd /d "D:\Dev\DESKTOP\Student_Placement_Prediction"

call venv\Scripts\activate

echo.
echo ============================================
echo   Starting AI Student Placement Prediction
echo ============================================
echo.

python -m streamlit run app.py

pause