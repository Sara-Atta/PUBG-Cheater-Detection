@echo off
cd /d "%~dp0"
if not exist ".venv\ready.txt" (
    echo First run: installing the libraries. This needs internet and a few minutes.
    py -m venv .venv
    ".venv\Scripts\python.exe" -m pip install -r requirements.txt && echo ready> ".venv\ready.txt"
)
if not exist ".venv\ready.txt" (
    echo The setup did not finish. Check Python and the internet, then open this file again.
    pause
    exit /b
)
echo The website opens in a few seconds. Keep this window open.
start "" /min cmd /c "timeout /t 6 >nul & start http://127.0.0.1:5000"
".venv\Scripts\python.exe" app.py
pause
