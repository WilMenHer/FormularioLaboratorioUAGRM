# ================================================
# Script para iniciar el Formulario del laboratorio de Electromecanica
# Autor: William Andres Menacho Herbas 
# ================================================

# Carpeta base (donde está este script)
$BaseDir = Split-Path -Parent $MyInvocation.MyCommand.Definition

# Rutas relativas
$BackendPath = Join-Path $BaseDir "backend"
$FrontendPath = $BaseDir
# Python del entorno virtual
$PythonExe = Join-Path $BackendPath "venv\Scripts\python.exe"
$AppFile = Join-Path $BackendPath "app.py"

# Log
$LogDir = Join-Path $BaseDir "logs"
if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir | Out-Null }
$LogFile = Join-Path $LogDir ("inicio_{0}.log" -f (Get-Date -Format "yyyyMMdd_HHmmss"))
Start-Transcript -Path $LogFile -Append
Write-Host "  Iniciando FORM_LAB_ELECTRO-TEST1"
Write-Host "  Carpeta base: $BaseDir"

# Verificar que Python exista
if (-not (Test-Path $PythonExe)) {
    Write-Host "No se encontró Python en: $PythonExe"
    Write-Host "Verifica que el entorno virtual esté creado (venv)."
    Stop-Transcript
    exit
}

# Iniciar backend
Write-Host "Iniciando backend..."
Start-Process powershell -ArgumentList "-NoExit","-Command","cd `"$BackendPath`"; & `"$PythonExe`" `"$AppFile`""
Start-Sleep -Seconds 2

# Iniciar frontend
Write-Host "Iniciando frontend (Vite)..."
Start-Process powershell -ArgumentList "-NoExit","-Command","cd `"$FrontendPath`"; npm run dev"
Start-Sleep -Seconds 5

# Abrir el navegador en la página
$URL = "http://localhost:5173"
Write-Host "Abriendo navegador en $URL..."
Start-Process "brave.exe" $URL -ErrorAction SilentlyContinue
if ($?) { Write-Host "Navegador abierto correctamente." }
else { Start-Process "chrome.exe" $URL -ErrorAction SilentlyContinue }
Write-Host "Sistema iniciado. Página: $URL"

Stop-Transcript
