@echo off
REM open_browser.bat - Acepta %1 como URL opcional
set URL=%1
if "%URL%"=="" set URL=https://www.google.com
start "" "%URL%" >nul 2>&1