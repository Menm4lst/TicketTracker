"""
Diálogo mejorado para TicketTracker Pro con funcionalidad de copia
"""

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QGridLayout, QPushButton, 
    QLabel, QLineEdit, QTextEdit, QComboBox, QGroupBox, QFrame,
    QScrollArea, QTabWidget, QWidget, QMessageBox, QApplication
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QTextOption, QClipboard
from premium_theme import PremiumIcons
import json
from datetime import datetime

class ImprovedTicketDialog(QDialog):
    """Diálogo mejorado para crear/editar tickets con funcionalidad avanzada"""
    
    ticket_saved = pyqtSignal(dict)
    
    def __init__(self, parent=None, ticket=None):
        super().__init__(parent)
        self.ticket = ticket
        self.result_data = None
        self.is_editing = ticket is not None
        self.setup_ui()
        self.load_data()
        self.apply_premium_style()
        
    def setup_ui(self):
        """Configurar interfaz mejorada del diálogo"""
        # Configuración de ventana
        if self.is_editing:
            ticket_id = self.ticket.get('id', 'N/A') if self.ticket else 'N/A'
            self.setWindowTitle(f"✏️ Editar Ticket - ID: {ticket_id}")
        else:
            self.setWindowTitle("✨ Nuevo Ticket")
            
        self.setFixedSize(800, 900)
        self.setModal(True)
        
        # Layout principal con scroll
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Crear área de scroll
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        
        # Widget contenedor principal
        container = QWidget()
        container_layout = QVBoxLayout(container)
        container_layout.setSpacing(20)
        container_layout.setContentsMargins(24, 24, 24, 24)
        
        # Header con información del ticket
        self.create_header(container_layout)
        
        # Pestañas para organizar mejor la información
        self.create_tabs(container_layout)
        
        # Botones de acción
        self.create_action_buttons(container_layout)
        
        # Agregar container al scroll
        scroll_area.setWidget(container)
        main_layout.addWidget(scroll_area)
        
    def create_header(self, layout):
        """Crear header con información del ticket"""
        header_frame = QFrame()
        header_frame.setFrameStyle(QFrame.Shape.StyledPanel)
        header_layout = QVBoxLayout(header_frame)
        header_layout.setContentsMargins(20, 16, 20, 16)
        
        # Título principal
        if self.is_editing:
            title_text = f"✏️ Editando Ticket"
            subtitle_text = f"ID: {self.ticket.get('id', 'N/A')} • Creado: {self.ticket.get('fecha_creacion', 'N/A')}"
        else:
            title_text = "✨ Creando Nuevo Ticket"
            subtitle_text = "Complete la información del ticket"
        
        title_label = QLabel(title_text)
        title_label.setProperty("class", "title")
        header_layout.addWidget(title_label)
        
        subtitle_label = QLabel(subtitle_text)
        subtitle_label.setProperty("class", "subtitle")
        header_layout.addWidget(subtitle_label)
        
        layout.addWidget(header_frame)
    
    def create_tabs(self, layout):
        """Crear pestañas organizadas"""
        self.tab_widget = QTabWidget()
        
        # Pestaña 1: Información General
        self.create_general_tab()
        
        # Pestaña 2: Detalles Técnicos
        self.create_technical_tab()
        
        # Pestaña 3: Gestión (solo para edición)
        if self.is_editing:
            self.create_management_tab()
        
        # Pestaña 4: Resumen Copiable
        self.create_summary_tab()
        
        layout.addWidget(self.tab_widget)
    
    def create_general_tab(self):
        """Crear pestaña de información general"""
        general_tab = QWidget()
        layout = QVBoxLayout(general_tab)
        layout.setSpacing(20)
        
        # Información del cliente
        client_group = QGroupBox(f"{PremiumIcons.get_icon('client')} Información del Cliente")
        client_layout = QVBoxLayout(client_group)
        
        client_layout.addWidget(QLabel("Cliente / Empresa:"))
        self.client_edit = QLineEdit()
        self.client_edit.setPlaceholderText("Nombre completo del cliente o empresa...")
        client_layout.addWidget(self.client_edit)
        
        layout.addWidget(client_group)
        
        # Problema principal
        problem_group = QGroupBox(f"{PremiumIcons.get_icon('problem')} Problema Principal")
        problem_layout = QVBoxLayout(problem_group)
        
        problem_layout.addWidget(QLabel("Resumen del problema:"))
        self.problem_edit = QLineEdit()
        self.problem_edit.setPlaceholderText("Descripción breve y clara del problema...")
        problem_layout.addWidget(self.problem_edit)
        
        problem_layout.addWidget(QLabel("Descripción detallada:"))
        self.description_edit = QTextEdit()
        self.description_edit.setPlaceholderText(
            "Descripción completa del problema:\n"
            "• Síntomas observados\n"
            "• Cuándo comenzó el problema\n"
            "• Pasos para reproducir el error\n"
            "• Mensajes de error específicos\n"
            "• Hardware/software involucrado"
        )
        self.description_edit.setMaximumHeight(150)
        problem_layout.addWidget(self.description_edit)
        
        layout.addWidget(problem_group)
        
        self.tab_widget.addTab(general_tab, "📋 General")
    
    def create_technical_tab(self):
        """Crear pestaña de detalles técnicos"""
        technical_tab = QWidget()
        layout = QVBoxLayout(technical_tab)
        layout.setSpacing(20)
        
        # Estado y prioridad
        status_group = QGroupBox(f"{PremiumIcons.get_icon('status')} Estado y Prioridad")
        status_layout = QGridLayout(status_group)
        
        status_layout.addWidget(QLabel("Estado actual:"), 0, 0)
        self.status_combo = QComboBox()
        self.status_combo.addItems(["Pendiente", "En Progreso", "Completado"])
        status_layout.addWidget(self.status_combo, 0, 1)
        
        status_layout.addWidget(QLabel("Prioridad:"), 0, 2)
        self.priority_combo = QComboBox()
        self.priority_combo.addItems(["Baja", "Media", "Alta", "Crítica"])
        status_layout.addWidget(self.priority_combo, 0, 3)
        
        status_layout.addWidget(QLabel("Técnico asignado:"), 1, 0)
        self.technician_edit = QLineEdit()
        self.technician_edit.setPlaceholderText("Nombre del técnico responsable...")
        status_layout.addWidget(self.technician_edit, 1, 1, 1, 3)
        
        layout.addWidget(status_group)
        
        # Información técnica adicional
        tech_info_group = QGroupBox("🔧 Información Técnica")
        tech_layout = QVBoxLayout(tech_info_group)
        
        tech_layout.addWidget(QLabel("Ubicación / Equipo:"))
        self.location_edit = QLineEdit()
        self.location_edit.setPlaceholderText("Ubicación física, nombre del equipo, dirección IP...")
        tech_layout.addWidget(self.location_edit)
        
        tech_layout.addWidget(QLabel("Sistema operativo / Software:"))
        self.system_edit = QLineEdit()
        self.system_edit.setPlaceholderText("Windows 11, Office 365, antivirus, etc...")
        tech_layout.addWidget(self.system_edit)
        
        tech_layout.addWidget(QLabel("Tiempo estimado (horas):"))
        self.time_edit = QLineEdit()
        self.time_edit.setPlaceholderText("Tiempo estimado para resolver el problema...")
        tech_layout.addWidget(self.time_edit)
        
        layout.addWidget(tech_info_group)
        
        self.tab_widget.addTab(technical_tab, "🔧 Técnico")
    
    def create_management_tab(self):
        """Crear pestaña de gestión (solo para edición)"""
        management_tab = QWidget()
        layout = QVBoxLayout(management_tab)
        layout.setSpacing(20)
        
        # Solución aplicada
        solution_group = QGroupBox(f"{PremiumIcons.get_icon('success')} Solución Aplicada")
        solution_layout = QVBoxLayout(solution_group)
        
        solution_layout.addWidget(QLabel("Pasos realizados para solucionar:"))
        self.solution_edit = QTextEdit()
        self.solution_edit.setPlaceholderText(
            "Detalle paso a paso de la solución:\n"
            "• Diagnóstico realizado\n"
            "• Acciones tomadas\n"
            "• Configuraciones modificadas\n"
            "• Software/hardware instalado\n"
            "• Pruebas realizadas\n"
            "• Estado final del sistema"
        )
        self.solution_edit.setMaximumHeight(150)
        solution_layout.addWidget(self.solution_edit)
        
        layout.addWidget(solution_group)
        
        # Notas adicionales
        notes_group = QGroupBox("📝 Notas y Observaciones")
        notes_layout = QVBoxLayout(notes_group)
        
        notes_layout.addWidget(QLabel("Observaciones adicionales:"))
        self.notes_edit = QTextEdit()
        self.notes_edit.setPlaceholderText(
            "Notas adicionales:\n"
            "• Recomendaciones para el cliente\n"
            "• Problemas pendientes\n"
            "• Seguimiento necesario\n"
            "• Contactos adicionales"
        )
        self.notes_edit.setMaximumHeight(120)
        notes_layout.addWidget(self.notes_edit)
        
        layout.addWidget(notes_group)
        
        self.tab_widget.addTab(management_tab, "📊 Gestión")
    
    def create_summary_tab(self):
        """Crear pestaña de resumen copiable"""
        summary_tab = QWidget()
        layout = QVBoxLayout(summary_tab)
        layout.setSpacing(20)
        
        # Botones de copia
        copy_buttons_layout = QHBoxLayout()
        
        copy_all_btn = QPushButton("📋 Copiar Todo")
        copy_all_btn.setProperty("class", "primary")
        copy_all_btn.clicked.connect(self.copy_all_info)
        
        copy_summary_btn = QPushButton("📄 Copiar Resumen")
        copy_summary_btn.setProperty("class", "secondary")
        copy_summary_btn.clicked.connect(self.copy_summary)
        
        copy_json_btn = QPushButton("🔗 Copiar JSON")
        copy_json_btn.setProperty("class", "secondary")
        copy_json_btn.clicked.connect(self.copy_json)
        
        copy_buttons_layout.addWidget(copy_all_btn)
        copy_buttons_layout.addWidget(copy_summary_btn)
        copy_buttons_layout.addWidget(copy_json_btn)
        copy_buttons_layout.addStretch()
        
        layout.addLayout(copy_buttons_layout)
        
        # Área de texto del resumen
        summary_group = QGroupBox("📋 Resumen del Ticket")
        summary_layout = QVBoxLayout(summary_group)
        
        self.summary_text = QTextEdit()
        self.summary_text.setReadOnly(True)
        self.summary_text.setFont(QFont("Consolas", 10))
        summary_layout.addWidget(self.summary_text)
        
        layout.addWidget(summary_group)
        
        self.tab_widget.addTab(summary_tab, "📋 Resumen")
    
    def create_action_buttons(self, layout):
        """Crear botones de acción"""
        button_frame = QFrame()
        button_layout = QHBoxLayout(button_frame)
        button_layout.setContentsMargins(20, 16, 20, 16)
        
        # Botón de actualizar resumen
        update_summary_btn = QPushButton("🔄 Actualizar Resumen")
        update_summary_btn.setProperty("class", "secondary")
        update_summary_btn.clicked.connect(self.update_summary)
        button_layout.addWidget(update_summary_btn)
        
        button_layout.addStretch()
        
        # Botones principales
        cancel_btn = QPushButton("Cancelar")
        cancel_btn.setProperty("class", "secondary")
        cancel_btn.clicked.connect(self.reject)
        
        save_icon = PremiumIcons.get_icon('save')
        save_btn = QPushButton(f"{save_icon} Guardar Ticket")
        save_btn.setProperty("class", "primary")
        save_btn.clicked.connect(self.save_ticket)
        save_btn.setDefault(True)
        
        button_layout.addWidget(cancel_btn)
        button_layout.addWidget(save_btn)
        
        layout.addWidget(button_frame)
    
    def load_data(self):
        """Cargar datos del ticket si es edición"""
        if self.ticket:
            self.client_edit.setText(self.ticket.get('cliente', ''))
            self.problem_edit.setText(self.ticket.get('problema', ''))
            self.description_edit.setPlainText(self.ticket.get('descripcion', ''))
            
            # Campos técnicos
            self.location_edit.setText(self.ticket.get('ubicacion', ''))
            self.system_edit.setText(self.ticket.get('sistema', ''))
            self.time_edit.setText(self.ticket.get('tiempo_estimado', ''))
            
            # Estado y prioridad
            status = self.ticket.get('estado', 'Pendiente')
            index = self.status_combo.findText(status)
            if index >= 0:
                self.status_combo.setCurrentIndex(index)
            
            priority = self.ticket.get('prioridad', 'Media')
            index = self.priority_combo.findText(priority)
            if index >= 0:
                self.priority_combo.setCurrentIndex(index)
            
            self.technician_edit.setText(self.ticket.get('tecnico', ''))
            
            # Campos de gestión (solo si existen)
            if hasattr(self, 'solution_edit'):
                self.solution_edit.setPlainText(self.ticket.get('solucion', ''))
            if hasattr(self, 'notes_edit'):
                self.notes_edit.setPlainText(self.ticket.get('notas', ''))
        
        # Actualizar resumen inicial
        self.update_summary()
    
    def update_summary(self):
        """Actualizar el resumen del ticket"""
        summary = self.generate_summary()
        self.summary_text.setPlainText(summary)
    
    def generate_summary(self):
        """Generar resumen formateado del ticket"""
        client = self.client_edit.text() or "No especificado"
        problem = self.problem_edit.text() or "No especificado"
        description = self.description_edit.toPlainText() or "No especificada"
        status = self.status_combo.currentText()
        priority = self.priority_combo.currentText()
        technician = self.technician_edit.text() or "No asignado"
        
        # Campos adicionales
        location = getattr(self, 'location_edit', None)
        location_text = location.text() if location else "No especificada"
        
        system = getattr(self, 'system_edit', None)
        system_text = system.text() if system else "No especificado"
        
        time_est = getattr(self, 'time_edit', None)
        time_text = time_est.text() if time_est else "No estimado"
        
        # Información de edición
        ticket_id = self.ticket.get('id', 'NUEVO') if self.ticket else 'NUEVO'
        creation_date = self.ticket.get('fecha_creacion', 'Ahora') if self.ticket else 'Ahora'
        
        summary = f"""
╔════════════════════════════════════════════════════════════════╗
║                      TICKET DE SOPORTE TÉCNICO                ║
╠════════════════════════════════════════════════════════════════╣
║ ID: {ticket_id:<20} Fecha: {creation_date:<25} ║
║ Estado: {status:<15} Prioridad: {priority:<20} ║
╚════════════════════════════════════════════════════════════════╝

👤 CLIENTE:
{client}

🔧 PROBLEMA:
{problem}

📋 DESCRIPCIÓN DETALLADA:
{description}

🖥️ INFORMACIÓN TÉCNICA:
• Ubicación/Equipo: {location_text}
• Sistema/Software: {system_text}
• Tiempo estimado: {time_text}

👨‍💻 TÉCNICO ASIGNADO:
{technician}
"""
        
        # Agregar solución si existe
        if hasattr(self, 'solution_edit') and self.solution_edit.toPlainText():
            solution = self.solution_edit.toPlainText()
            summary += f"""
✅ SOLUCIÓN APLICADA:
{solution}
"""
        
        # Agregar notas si existen
        if hasattr(self, 'notes_edit') and self.notes_edit.toPlainText():
            notes = self.notes_edit.toPlainText()
            summary += f"""
📝 NOTAS ADICIONALES:
{notes}
"""
        
        summary += f"""
{'='*64}
Generado por TicketTracker Pro - {datetime.now().strftime('%d/%m/%Y %H:%M')}
"""
        
        return summary
    
    def copy_all_info(self):
        """Copiar toda la información al portapapeles"""
        summary = self.generate_summary()
        clipboard = QApplication.clipboard()
        clipboard.setText(summary)
        QMessageBox.information(self, "Copiado", "✅ Información completa copiada al portapapeles")
    
    def copy_summary(self):
        """Copiar resumen breve al portapapeles"""
        client = self.client_edit.text() or "No especificado"
        problem = self.problem_edit.text() or "No especificado"
        status = self.status_combo.currentText()
        priority = self.priority_combo.currentText()
        
        summary = f"Cliente: {client} | Problema: {problem} | Estado: {status} | Prioridad: {priority}"
        
        clipboard = QApplication.clipboard()
        clipboard.setText(summary)
        QMessageBox.information(self, "Copiado", "✅ Resumen breve copiado al portapapeles")
    
    def copy_json(self):
        """Copiar datos en formato JSON al portapapeles"""
        data = self.get_ticket_data()
        json_str = json.dumps(data, indent=2, ensure_ascii=False)
        
        clipboard = QApplication.clipboard()
        clipboard.setText(json_str)
        QMessageBox.information(self, "Copiado", "✅ Datos JSON copiados al portapapeles")
    
    def get_ticket_data(self):
        """Obtener datos del ticket como diccionario"""
        data = {
            'cliente': self.client_edit.text().strip(),
            'problema': self.problem_edit.text().strip(),
            'descripcion': self.description_edit.toPlainText().strip(),
            'estado': self.status_combo.currentText(),
            'prioridad': self.priority_combo.currentText(),
            'tecnico': self.technician_edit.text().strip(),
            'ubicacion': getattr(self, 'location_edit', None) and self.location_edit.text().strip() or '',
            'sistema': getattr(self, 'system_edit', None) and self.system_edit.text().strip() or '',
            'tiempo_estimado': getattr(self, 'time_edit', None) and self.time_edit.text().strip() or ''
        }
        
        if hasattr(self, 'solution_edit'):
            data['solucion'] = self.solution_edit.toPlainText().strip()
        
        if hasattr(self, 'notes_edit'):
            data['notas'] = self.notes_edit.toPlainText().strip()
        
        return data
    
    def save_ticket(self):
        """Guardar ticket con validaciones mejoradas"""
        # Validaciones
        if not self.client_edit.text().strip():
            QMessageBox.warning(self, "Validación", "❌ El campo Cliente es obligatorio")
            self.tab_widget.setCurrentIndex(0)  # Ir a pestaña General
            self.client_edit.setFocus()
            return
        
        if not self.problem_edit.text().strip():
            QMessageBox.warning(self, "Validación", "❌ El campo Problema es obligatorio")
            self.tab_widget.setCurrentIndex(0)  # Ir a pestaña General
            self.problem_edit.setFocus()
            return
        
        # Obtener datos
        self.result_data = self.get_ticket_data()
        
        # Emitir señal y cerrar
        self.ticket_saved.emit(self.result_data)
        self.accept()
    
    def apply_premium_style(self):
        """Aplicar estilos premium al diálogo"""
        from premium_theme import PremiumDarkTheme
        self.setStyleSheet(PremiumDarkTheme.get_premium_style())