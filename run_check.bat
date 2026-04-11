@echo off
echo Starting livestock disease detection app...
venv\Scripts\python.exe app.py > flask_run.log 2>&1
echo Exit code: %ERRORLEVEL%
echo Check flask_run.log for details
pause
