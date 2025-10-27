@echo off
echo.
echo ========================================
echo   🎯 TICKETTRACKER PRO - INICIO RAPIDO
echo ========================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python no está instalado o no está en el PATH
    echo.
    echo 💡 Soluciones:
    echo 1. Instala Python desde https://python.org
    echo 2. Asegurate de marcar "Add Python to PATH" durante la instalacion
    echo 3. Reinicia el sistema despues de instalar
    echo.
    pause
    exit /b 1
)

echo ✅ Python detectado correctamente
echo.

REM Verificar si PyQt6 está instalado
python -c "import PyQt6" >nul 2>&1
if errorlevel 1 (
    echo 📦 PyQt6 no está instalado. Instalando...
    echo.
    pip install PyQt6 PyQt6-tools
    if errorlevel 1 (
        echo ❌ Error al instalar PyQt6
        echo 💡 Intenta ejecutar como administrador
        pause
        exit /b 1
    )
    echo ✅ PyQt6 instalado correctamente
    echo.
)

echo 🚀 Iniciando TicketTracker Pro...
echo.

REM Ejecutar la aplicación
python main_pyqt6.py

if errorlevel 1 (
    echo.
    echo ❌ Error al ejecutar la aplicación
    echo 💡 Verifica que todos los archivos estén presentes
    echo.
    pause
)

echo.
echo 👋 ¡Gracias por usar TicketTracker Pro!
pause