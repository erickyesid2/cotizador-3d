@echo off
chcp 65001 >nul
title Ejecutor - Calculadora de Impresion 3D (v0.0.0)
cd /d "%~dp0"

echo ========================================================
echo   Iniciando Calculadora de Impresion 3D (v0.0.0)
echo ========================================================
echo.

echo [1/2] Verificando dependencias (Flet)...
py -3.14 -c "import flet" 2>nul
if %errorlevel% neq 0 (
    echo Flet no encontrado. Instalando desde requirements.txt...
    py -3.14 -m pip install -r requirements.txt
) else (
    echo Dependencias listas.
)

echo.
echo [2/2] Abriendo la aplicacion...
py -3.14 main.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Ocurrio un problema al ejecutar main.py.
    pause
)
