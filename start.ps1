# 🎯 TicketTracker Pro - Instalación Rápida PowerShell

Write-Host ""
Write-Host "========================================"
Write-Host "  🎯 TICKETTRACKER PRO - SETUP"
Write-Host "========================================"
Write-Host ""

# Verificar si Python está instalado
try {
    $pythonVersion = python --version 2>$null
    Write-Host "✅ Python detectado: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Error: Python no está instalado o no está en el PATH" -ForegroundColor Red
    Write-Host ""
    Write-Host "💡 Soluciones:" -ForegroundColor Yellow
    Write-Host "1. Instala Python desde https://python.org"
    Write-Host "2. Asegúrate de marcar 'Add Python to PATH' durante la instalación"
    Write-Host "3. Reinicia PowerShell después de instalar"
    Write-Host ""
    Read-Host "Presiona Enter para salir"
    exit 1
}

Write-Host ""

# Verificar e instalar PyQt6
try {
    python -c "import PyQt6" 2>$null
    Write-Host "✅ PyQt6 ya está instalado" -ForegroundColor Green
} catch {
    Write-Host "📦 Instalando PyQt6..." -ForegroundColor Yellow
    Write-Host ""
    
    try {
        pip install PyQt6 PyQt6-tools
        Write-Host "✅ PyQt6 instalado correctamente" -ForegroundColor Green
    } catch {
        Write-Host "❌ Error al instalar PyQt6" -ForegroundColor Red
        Write-Host "💡 Intenta ejecutar PowerShell como administrador" -ForegroundColor Yellow
        Read-Host "Presiona Enter para salir"
        exit 1
    }
}

Write-Host ""
Write-Host "🚀 Iniciando TicketTracker Pro..." -ForegroundColor Cyan
Write-Host ""

# Ejecutar la aplicación
try {
    python main_pyqt6.py
} catch {
    Write-Host ""
    Write-Host "❌ Error al ejecutar la aplicación" -ForegroundColor Red
    Write-Host "💡 Verifica que el archivo main_pyqt6.py esté presente" -ForegroundColor Yellow
    Write-Host ""
}

Write-Host ""
Write-Host "👋 ¡Gracias por usar TicketTracker Pro!" -ForegroundColor Green
Read-Host "Presiona Enter para salir"