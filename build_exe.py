"""
Script para crear un ejecutable de TicketTracker PyQt6 usando PyInstaller
"""

import os
import subprocess
import sys

def create_executable():
    """Crear ejecutable de la aplicación"""
    
    print("🚀 Creando ejecutable de TicketTracker Pro (PyQt6)...")
    
    # Verificar que PyInstaller esté instalado
    try:
        import PyInstaller
        print("✅ PyInstaller encontrado")
    except ImportError:
        print("❌ PyInstaller no está instalado")
        print("Instalando PyInstaller...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
            print("✅ PyInstaller instalado exitosamente")
        except subprocess.CalledProcessError:
            print("❌ Error al instalar PyInstaller")
            return False
    
    # Parámetros para PyInstaller
    cmd = [
        "pyinstaller",
        "--onefile",           # Un solo archivo ejecutable
        "--windowed",          # Sin consola (aplicación de ventana)
        "--name", "TicketTrackerPro",
        "--icon", "icon.ico" if os.path.exists("icon.ico") else None,
        "--add-data", "README.md;.",  # Incluir README
        "--hidden-import", "PyQt6",
        "--hidden-import", "PyQt6.QtWidgets",
        "--hidden-import", "PyQt6.QtCore",
        "--hidden-import", "PyQt6.QtGui",
        "--hidden-import", "json",
        "--hidden-import", "uuid",
        "main_pyqt6.py"
    ]
    
    # Remover parámetros None
    cmd = [param for param in cmd if param is not None]
    
    try:
        print("🔨 Ejecutando PyInstaller...")
        print(f"Comando: {' '.join(cmd)}")
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Ejecutable creado exitosamente!")
            print("📁 El ejecutable se encuentra en: dist/TicketTrackerPro.exe")
            
            # Mostrar tamaño del archivo
            exe_path = "dist/TicketTrackerPro.exe"
            if os.path.exists(exe_path):
                size_mb = os.path.getsize(exe_path) / (1024 * 1024)
                print(f"📏 Tamaño del ejecutable: {size_mb:.2f} MB")
            
            print("\n🎉 ¡Listo! Puedes distribuir el archivo TicketTrackerPro.exe")
            print("💡 El ejecutable es independiente y no requiere Python ni PyQt6 instalados")
            print("🎨 Incluye interfaz moderna optimizada para Windows 11")
            
            return True
        else:
            print("❌ Error al crear el ejecutable:")
            print(result.stderr)
            return False
            
    except FileNotFoundError:
        print("❌ PyInstaller no se encontró en el PATH")
        return False
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False

def clean_build_files():
    """Limpiar archivos temporales de la compilación"""
    import shutil
    
    dirs_to_remove = ["build", "__pycache__"]
    files_to_remove = ["TicketTrackerPro.spec"]
    
    print("🧹 Limpiando archivos temporales...")
    
    for dir_name in dirs_to_remove:
        if os.path.exists(dir_name):
            try:
                shutil.rmtree(dir_name)
                print(f"🗑️ Eliminado directorio: {dir_name}")
            except Exception as e:
                print(f"⚠️ No se pudo eliminar {dir_name}: {e}")
    
    for file_name in files_to_remove:
        if os.path.exists(file_name):
            try:
                os.remove(file_name)
                print(f"🗑️ Eliminado archivo: {file_name}")
            except Exception as e:
                print(f"⚠️ No se pudo eliminar {file_name}: {e}")

if __name__ == "__main__":
    print("=" * 50)
    print("🎯 TICKET TRACKER - GENERADOR DE EJECUTABLE")
    print("=" * 50)
    
    # Verificar que estamos en el directorio correcto
    if not os.path.exists("main_pyqt6.py"):
        print("❌ Error: No se encuentra main_pyqt6.py en el directorio actual")
        print("💡 Asegúrate de ejecutar este script desde el directorio del proyecto")
        sys.exit(1)
    
    success = create_executable()
    
    if success:
        clean_build_files()
        print("\n" + "=" * 50)
        print("✅ PROCESO COMPLETADO EXITOSAMENTE")
        print("=" * 50)
        print("📋 Instrucciones:")
        print("1. El ejecutable está en: dist/TicketTrackerPro.exe")
        print("2. Puedes copiarlo a cualquier PC con Windows")
        print("3. No requiere Python instalado para funcionar")
        print("4. Los datos se guardan en el mismo directorio del .exe")
    else:
        print("\n" + "=" * 50)
        print("❌ PROCESO FALLÓ")
        print("=" * 50)
        print("💡 Consejos para solucionar problemas:")
        print("- Verifica que Python esté instalado correctamente")
        print("- Asegúrate de tener permisos de escritura en el directorio")
        print("- Intenta ejecutar: pip install pyinstaller")
    
    input("\nPresiona Enter para salir...")