@echo off
chcp 65001 >nul 2>&1
title Beijing Metro PWA Launcher
cd /d "%~dp0"

echo.
echo  ============================================================
echo     Beijing Metro PWA - One-click Launcher (Windows)
echo  ============================================================
echo.

set PY_CMD=
where py >nul 2>&1
if %errorlevel%==0 set PY_CMD=py -3
if not defined PY_CMD (
    where python >nul 2>&1
    if %errorlevel%==0 set PY_CMD=python
)
if not defined PY_CMD (
    echo [ERROR] Python not found.
    echo Please install Python 3.6+ from https://www.python.org/downloads/
    echo IMPORTANT: check the box 'Add Python to PATH' during install.
    echo.
    pause
    exit /b 1
)

echo [INFO] Starting server using: %PY_CMD%
echo.

set PORT=8080
for /L %%p in (8080,1,8089) do (
    netstat -ano ^| findstr ":%%p " ^| findstr LISTENING >nul
    if errorlevel 1 (
        set PORT=%%p
        goto :port_found
    )
)
:port_found

echo [INFO] Using port: %PORT%
echo [INFO] Browser will open automatically in 3 seconds...
echo.
echo  ============================================================
echo    URL: http://localhost:%PORT%/
echo    Close this window to stop the server.
echo  ============================================================
echo.

start /min cmd /c "timeout /t 3 /nobreak >nul ^&^& start http://localhost:%PORT%/"

%PY_CMD% -m http.server %PORT%

pause
