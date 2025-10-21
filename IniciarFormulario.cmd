@echo off
:: ================================================
:: Script para iniciar el sistema FORM_LAB_ELECTRO
:: Autor: William Andres Menacho Herbas 
:: ================================================

powershell -ExecutionPolicy Bypass -File "%~dp0IniciarSistema.ps1"

:: Esperar unos segundos antes de abrir navegador
timeout /t 5 >nul

:: Abrir el navegador
start msedge "http://localhost:5173" || start brave "http://localhost:5173"

pause
