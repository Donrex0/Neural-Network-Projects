@echo off
setlocal
python WEEK_2\PROJECT_2A_CODE_SWITCHING_PREPROCESSING\run_project.py
if errorlevel 1 exit /b 1
python WEEK_2\PROJECT_2B_KAMTOK_BPE_TOKENISER\run_project.py
if errorlevel 1 exit /b 1
echo Available real-data experiments completed. See PROJECT_STATUS.md for pending evidence.
