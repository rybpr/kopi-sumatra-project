@echo off
title e-CRM Kopi Masgart Jaya
cd /d "%~dp0"

if exist "%~dp0node.exe" (
  set "NODE=%~dp0node.exe"
) else (
  set "NODE=node"
)

echo.
echo   e-CRM Kopi Masgart Jaya
echo   -----------------------

"%NODE%" -e "require('node:sqlite')" >nul 2>&1
if errorlevel 1 (
  echo.
  echo   Node.js tidak ditemukan, atau versinya di bawah 22.5.
  echo   Pasang dari https://nodejs.org lalu jalankan lagi.
  echo.
  pause
  exit /b 1
)

echo.
echo   Membuka http://localhost:3000
start "" http://localhost:3000
echo   Tutup jendela ini untuk mematikan server.
echo.

"%NODE%" server.js

pause
