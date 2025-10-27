# 🎯 TicketTracker

**Control total de tickets técnicos • Productividad sin olvidos**

## 📋 Descripción

TicketTracker es una aplicación moderna y profesional diseñada específicamente para técnicos de PC que necesitan un sistema eficiente de gestión de tickets sin olvidos. Con una interfaz elegante de tema oscuro y acentos dorados, proporciona todas las herramientas necesarias para un seguimiento completo de tickets técnicos.

## ✨ Características Principales

### 🎨 Interfaz Moderna
- **Tema oscuro premium** con acentos dorados (#FFD700)
- **Diseño profesional** optimizado para Windows 11
- **Iconografía consistente** y visual atractiva
- **Tipografía limpia** con Segoe UI

### 🎫 Gestión de Tickets
- **Creación rápida** de tickets con formulario completo
- **Edición avanzada** con diálogo por pestañas
- **Estados múltiples**: Pendiente, En Progreso, Completado
- **Niveles de prioridad**: Baja, Media, Alta, Crítica
- **Asignación de técnicos** y seguimiento

### 📊 Funcionalidades Avanzadas
- **Exportación de datos** en formatos TXT y JSON
- **Sistema de copiar/pegar** optimizado para sistemas externos
- **Estadísticas detalladas** del sistema
- **Backup automático** y manual
- **Búsqueda y filtrado** de tickets

### ⌨️ Productividad
- **Atajos de teclado** para acciones frecuentes
- **Guardado automático** de datos
- **Interfaz responsiva** y fluida
- **Validaciones inteligentes**

## 🚀 Instalación y Uso

### Requisitos
- Python 3.8 o superior
- PyQt6
- Windows 10/11 (recomendado)

### Instalación
```bash
# Clonar o descargar el proyecto
cd TicketTracker

# Crear entorno virtual (recomendado)
python -m venv .venv

# Activar entorno virtual
.venv\Scripts\activate  # Windows

# Instalar dependencias
pip install PyQt6

# Ejecutar aplicación
python main_pyqt6.py
```

### Datos de Demostración
```bash
# Cargar tickets de ejemplo
python load_demo.py
```

## 📖 Guía de Usuario

### 🎫 Crear Nuevo Ticket
1. Clic en **"Nuevo Ticket"** o `Ctrl+N`
2. Completar información del cliente y problema
3. Asignar prioridad y técnico responsable
4. Guardar automáticamente

### ✏️ Editar Tickets
1. **Doble clic** en cualquier ticket de la lista
2. Usar el **diálogo con pestañas** para ver toda la información
3. Aprovechar las **opciones de copiar** para sistemas externos
4. Guardar cambios automáticamente

### 📤 Exportar Datos
1. Menú **Archivo → Exportar Tickets**
2. Elegir formato: **TXT** (reporte) o **JSON** (datos)
3. Incluye estadísticas y resumen automático

### ⌨️ Atajos de Teclado
- `Ctrl+N`: Nuevo ticket
- `Ctrl+E`: Exportar tickets
- `Delete`: Eliminar ticket seleccionado
- `Ctrl+Q`: Salir de la aplicación

## 🛠️ Estructura del Proyecto

```
TicketTracker/
├── main_pyqt6.py          # Aplicación principal
├── premium_theme.py       # Sistema de temas premium
├── improved_dialog.py     # Diálogo mejorado de edición
├── demo_tickets.json      # Tickets de demostración
├── load_demo.py          # Cargador de datos demo
├── requirements.txt      # Dependencias
└── tickets.json          # Datos de la aplicación
```

## 🎯 Funcionalidades del Menú

### 📁 Archivo
- Nuevo Ticket (`Ctrl+N`)
- Exportar Tickets (`Ctrl+E`)
- Salir (`Ctrl+Q`)

### ✏️ Edición
- Editar Ticket Seleccionado
- Eliminar Ticket (`Delete`)

### 🔧 Herramientas
- Estadísticas del Sistema
- Crear Backup Manual

### ❓ Ayuda
- **Acerca de**: Información del desarrollador
- **Contactar Desarrollador**: Información de ANTWARE
- **Documentación**: Guía completa de usuario

## 👨‍💻 Desarrollado por ANTWARE

**ANTWARE** es un desarrollador especializado en soluciones tecnológicas profesionales, enfocado en crear aplicaciones que resuelven problemas reales de productividad para empresas y profesionales técnicos.

### 💼 Servicios
- Desarrollo de aplicaciones personalizadas
- Automatización de procesos empresariales
- Soluciones de gestión y productividad
- Consultoría tecnológica especializada
- Soporte técnico y mantenimiento

### 🎯 Filosofía
Crear herramientas que realmente funcionen para profesionales que necesitan eficiencia sin comprometer la calidad.

## 📄 Licencia

© 2024 ANTWARE - Todos los derechos reservados

---

**TicketTracker** - Control total de tickets técnicos con productividad sin olvidos 🎯