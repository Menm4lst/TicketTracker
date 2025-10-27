# 🎯 TicketTracker

**Control total de tickets técnicos • Productividad sin olvidos**

## Sobre el proyecto

¿Te suena familiar la situación de terminar un trabajo técnico y después no recordar exactamente qué hiciste para documentarlo? TicketTracker nació precisamente de esa frustración diaria.

Esta aplicación está pensada para profesionales de IT que se la pasan corriendo entre un trabajo y otro, y al final del día necesitan documentar todo lo que hicieron. Con una interfaz sencilla pero profesional, te ayuda a mantener el control de tus tickets sin que sea una tarea pesada.

## Lo que incluye

### Interfaz que no molesta
- Tema oscuro que no cansa la vista (con algunos toques dorados porque se ve bien)
- Funciona bien en Windows 11, pero no es exclusivo
- Todo está donde lo esperas encontrar

### Manejo de tickets sin complicaciones
- Creas un ticket en segundos, sin formularios eternos
- Puedes editarlos después con un diálogo organizado por pestañas
- Estados básicos: Pendiente, En Progreso, Completado
- Prioridades: Baja, Media, Alta, Crítica
- Asignas técnicos y listo

### Cosas útiles para el día a día
- Exportas todo a TXT o JSON cuando lo necesites
- Hay opciones para copiar información rápido a otros sistemas
- Te muestra estadísticas básicas de lo que llevas
- Se respalda solo, pero también puedes hacer backup manual
- Buscas y filtras cuando tienes muchos tickets

### Pensado para trabajar rápido
- Atajos de teclado para lo más común
- Se guarda todo automáticamente
- No se traba ni se cuelga
- Te avisa si falta algo importante

## Cómo empezar

### Lo que necesitas
- Python 3.8 o más nuevo
- PyQt6 (se instala con pip)
- Funciona en Windows, pero debería andar en otros lados también

### Para instalarlo
```bash
# Bajas el proyecto
cd TicketTracker

# Si querés usar un entorno virtual (recomendado)
python -m venv .venv
.venv\Scripts\activate

# Instalas lo necesario
pip install PyQt6

# Y lo ejecutas
python main_pyqt6.py
```

### Si querés probar con datos de ejemplo
```bash
python load_demo.py
```

## Cómo usarlo

### Para crear un ticket nuevo
1. "Nuevo Ticket" o `Ctrl+N`
2. Completás los datos del cliente y qué problema tiene
3. Le ponés prioridad y asignás quién lo va a hacer
4. Se guarda solo

### Para editar un ticket
1. Doble clic en el ticket que querés cambiar
2. Se abre una ventana con pestañas para ver todo organizado
3. Podés copiar información rápido para pegarla en otros sistemas
4. Los cambios se guardan automáticamente

### Para exportar todo
1. Archivo → Exportar Tickets
2. Elegís TXT (para un reporte) o JSON (datos puros)
3. Te incluye estadísticas y un resumen

### Atajos útiles
- `Ctrl+N`: Ticket nuevo
- `Ctrl+E`: Exportar
- `Delete`: Borrar el ticket seleccionado
- `Ctrl+Q`: Cerrar la aplicación

## Archivos importantes

```
TicketTracker/
├── main_pyqt6.py          # La aplicación principal
├── premium_theme.py       # Los estilos y colores
├── improved_dialog.py     # La ventana para editar tickets
├── demo_tickets.json      # Tickets de ejemplo para probar
├── load_demo.py          # Script para cargar los tickets de ejemplo
├── requirements.txt      # Lo que necesitas instalar
└── tickets.json          # Acá se guardan tus tickets
```

## Los menús

### Archivo
- Nuevo Ticket (`Ctrl+N`)
- Exportar Tickets (`Ctrl+E`)
- Salir (`Ctrl+Q`)

### Edición
- Editar Ticket Seleccionado
- Eliminar Ticket (`Delete`)

### Herramientas
- Estadísticas del Sistema
- Crear Backup Manual

### Ayuda
- Acerca de: Info del desarrollador
- Contactar Desarrollador: Información de ANTWARE
- Documentación: Guía completa

## Desarrollado por ANTWARE

Este proyecto está pensado para profesionales de IT independientemente del sector en el que trabajen. Si sos de esos que andan corriendo todo el día arreglando problemas técnicos y al final del día te das cuenta de que no documentaste la mitad de lo que hiciste, esta herramienta es para vos.

La idea surgió de la frustración de muchos técnicos que, cuando están muy ocupados saltando de un trabajo a otro, se olvidan de cargar los tickets correspondientes. Después tienen que reconstruir todo de memoria, lo cual es un dolor de cabeza tanto para el técnico como para el cliente.

**ANTWARE** desarrolla herramientas prácticas para profesionales que necesitan soluciones que funcionen en el mundo real, no solo en teoría.

### Si necesitás algo personalizado
- Aplicaciones específicas para tu tipo de trabajo
- Automatización de tareas repetitivas
- Sistemas de gestión adaptados a tu flujo de trabajo
- Integración con sistemas existentes

La filosofía es simple: hacer herramientas que realmente uses, no que instales y después olvides.

## 📄 Licencia

© 2024 ANTWARE - Todos los derechos reservados

---

**TicketTracker** - Para que no se te escape ni un ticket 🎯