# 🎯 TicketTracker Pro - Gestor Profesional de Tickets

Una aplicación de escritorio moderna desarrollada con **PyQt6** para ayudar a los técnicos de PC a llevar un control profesional y eficiente de los tickets de soporte. Diseñada específicamente para Windows 11 con una interfaz visual mejorada.

## ✨ Características Principales

- **🎨 Interfaz moderna PyQt6**: Diseño profesional optimizado para Windows 11
- **📱 Diseño responsivo**: Interfaz adaptable con elementos visuales modernos
- **🎯 Gestión completa de tickets**: Crear, editar, eliminar y buscar tickets
- **👥 Campos inteligentes**: Cliente, problema, descripción, estado, prioridad, técnico asignado
- **🔍 Filtros avanzados**: Búsqueda por texto y múltiples filtros (estado, prioridad)
- **📊 Estadísticas en tiempo real**: Dashboard con métricas visuales
- **📄 Exportación múltiple**: TXT, JSON y CSV con reportes profesionales
- **💾 Persistencia automática**: Guardado automático con respaldos
- **⚙️ Configuración personalizable**: Temas, preferencias y ajustes
- **🎨 Tema claro y oscuro**: Adaptable a preferencias del usuario

## 🚀 Instalación y Uso

### Requisitos del Sistema
- **Python 3.8 o superior**
- **Windows 10/11** (interfaz optimizada para Windows 11)
- **4GB RAM mínimo** (recomendado 8GB)

### 💻 Instalación para Desarrolladores

1. **Clona el repositorio**
   ```bash
   git clone https://github.com/tu-usuario/tickettracker-pro.git
   cd tickettracker-pro
   ```

2. **Instala las dependencias**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ejecuta la aplicación**
   ```bash
   python main_pyqt6.py
   ```

### 📦 Instalación para Usuarios Finales

1. **Descargar ejecutable** (método recomendado)
   - Descarga `TicketTrackerPro.exe` desde releases
   - Ejecuta directamente, no requiere Python instalado

2. **Crear tu propio ejecutable**
   ```bash
   python build_exe.py
   ```

## 📋 Guía de Uso

### 🆕 Crear un Nuevo Ticket
1. Clic en **"✨ Nuevo Ticket"**
2. Completa la información del cliente
3. Describe el problema y detalles técnicos
4. Asigna estado, prioridad y técnico responsable
5. Guarda con **"💾 Guardar"**

### ✏️ Gestionar Tickets Existentes
- **Editar**: Doble clic en cualquier ticket de la tabla
- **Eliminar**: Selecciona ticket → **"🗑️ Eliminar"**
- **Buscar**: Barra de búsqueda inteligente en tiempo real
- **Filtrar**: Combinaciones de estado y prioridad
  
### 📊 Dashboard y Estadísticas
- **Vista general**: Métricas en tiempo real en la parte superior
- **Códigos de colores**: Estados y prioridades visuales
- **Contadores dinámicos**: Total, pendientes, en progreso, completados

### 📄 Exportación Profesional
1. Clic en **"📄 Exportar"**
2. Selecciona formato:
   - **TXT**: Reporte profesional legible
   - **JSON**: Datos estructurados para sistemas
   - **CSV**: Compatible con Excel/Sheets
3. Incluye estadísticas y resúmenes automáticos

## 🎨 Estados de Ticket

- **Pendiente**: Tickets recién creados que requieren atención
- **En Progreso**: Tickets que están siendo trabajados actualmente
- **Completado**: Tickets resueltos y cerrados

## 🔧 Prioridades

- **Baja**: Problemas menores, no urgentes
- **Media**: Problemas estándar (predeterminado)
- **Alta**: Problemas importantes que requieren atención rápida
- **Crítica**: Problemas urgentes que afectan operaciones críticas

## 💾 Almacenamiento de Datos

Los tickets se guardan automáticamente en un archivo `tickets.json` en el mismo directorio de la aplicación. Este archivo es portable y puede ser respaldado fácilmente.

## ⌨️ Atajos de Teclado

- **Ctrl+N**: Nuevo ticket
- **Enter**: Editar ticket seleccionado
- **Delete**: Eliminar ticket seleccionado
- **Ctrl+F**: Enfocar búsqueda
- **Escape**: Cancelar diálogos

## 🎯 Casos de Uso Típicos

### Para Técnicos de Campo
- Registra rápidamente cada cliente visitado
- Anota problemas encontrados y soluciones aplicadas
- Marca tickets como completados al finalizar
- Exporta reporte al final del día

### Para Supervisores
- Revisa el progreso diario de cada técnico
- Identifica tickets pendientes o de alta prioridad
- Exporta datos para sistemas de facturación

### Para Empresas de Soporte
- Lleva un registro histórico de todos los servicios
- Facilita el seguimiento de problemas recurrentes
- Mejora la documentación de procedimientos

## 🔄 Workflow Recomendado

1. **Al iniciar el día**: Revisa tickets pendientes
2. **Durante el trabajo**: Crea nuevos tickets para cada cliente/problema
3. **Al completar un servicio**: Actualiza el ticket con la solución aplicada
4. **Al finalizar el día**: Exporta el reporte y envía a supervisión

## ⚙️ Configuración Avanzada

Accede a **"⚙️ Config"** para personalizar:

- **👤 Técnico por defecto**: Auto-completa tus tickets
- **🏢 Nombre de empresa**: Aparece en reportes
- **💾 Respaldos automáticos**: Frecuencia y ubicación
- **🎨 Tema visual**: Claro, oscuro o automático
- **📄 Formato de exportación**: TXT, JSON o CSV por defecto

## 🛠️ Personalización y Extensión

### Para Desarrolladores
El código modular permite fácil personalización:

```python
# Agregar campos personalizados
class TicketDialog(QDialog):
    def setup_ui(self):
        # Añade tus campos aquí
        self.custom_field = QLineEdit()
```

### Extensiones Posibles
- 🌐 **API Integration**: Conectar con sistemas de ticketing
- 📧 **Email notifications**: Alertas automáticas
- 📱 **Mobile companion**: App móvil complementaria
- 🗄️ **Database backend**: PostgreSQL/MySQL
- 📈 **Advanced analytics**: Reportes con gráficos
- 🔗 **Network sync**: Sincronización entre equipos

## � Troubleshooting

### Problemas Comunes

**❌ Error al iniciar la aplicación**
```bash
# Reinstalar dependencias
pip install --upgrade PyQt6
```

**❌ Tickets no se guardan**
- Verifica permisos de escritura en el directorio
- Revisa que `tickets.json` no esté bloqueado

**❌ Interfaz se ve mal**
- Actualiza drivers de gráficos
- Prueba el tema alternativo en configuración

**❌ Exportación falla**
- Verifica espacio libre en disco
- Cierra archivos CSV/TXT abiertos

### 📞 Soporte Técnico

- **📋 Issues**: Reporta bugs en GitHub
- **💡 Features**: Sugiere mejoras
- **📚 Wiki**: Documentación completa
- **💬 Discussions**: Comunidad de usuarios

---

## 🏆 Creditos

**Desarrollado con ❤️ para técnicos de PC profesionales**

- **🎨 UI/UX**: Diseño inspirado en Fluent Design de Microsoft
- **⚡ Performance**: Optimizado para uso diario intensivo  
- **🔒 Reliability**: Respaldos automáticos y recuperación de datos
- **🌟 Experience**: Interface intuitiva que reduce tiempo de gestión

**¿Te gusta TicketTracker Pro? ⭐ Dale una estrella en GitHub!**