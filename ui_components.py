"""
Configuración y estilos adicionales para TicketTracker PyQt6
"""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QCheckBox, QSpinBox, QComboBox, QGroupBox, QTextEdit, QFrame
from PyQt6.QtCore import Qt, QSettings
from PyQt6.QtGui import QFont
import json
import os

class ConfigDialog(QWidget):
    """Diálogo de configuración de la aplicación"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.settings = QSettings("TechSupport", "TicketTracker")
        self.setWindowTitle("⚙️ Configuración - TicketTracker Pro")
        self.setFixedSize(500, 600)
        self.setWindowModality(Qt.WindowModality.ApplicationModal)
        self.setup_ui()
        self.load_settings()
    
    def setup_ui(self):
        """Configurar interfaz del diálogo"""
        layout = QVBoxLayout(self)
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Título
        title = QLabel("⚙️ Configuración")
        title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        layout.addWidget(title)
        
        # Configuración general
        general_group = QGroupBox("🔧 Configuración General")
        general_layout = QVBoxLayout(general_group)
        
        # Técnico por defecto
        general_layout.addWidget(QLabel("Técnico por defecto:"))
        self.default_tech_edit = QLineEdit()
        self.default_tech_edit.setPlaceholderText("Nombre del técnico que usa esta aplicación...")
        general_layout.addWidget(self.default_tech_edit)
        
        # Empresa
        general_layout.addWidget(QLabel("Nombre de la empresa:"))
        self.company_edit = QLineEdit()
        self.company_edit.setPlaceholderText("Nombre de tu empresa...")
        general_layout.addWidget(self.company_edit)
        
        layout.addWidget(general_group)
        
        # Configuración de respaldos
        backup_group = QGroupBox("💾 Respaldos Automáticos")
        backup_layout = QVBoxLayout(backup_group)
        
        self.auto_backup_check = QCheckBox("Crear respaldos automáticos")
        backup_layout.addWidget(self.auto_backup_check)
        
        backup_freq_layout = QHBoxLayout()
        backup_freq_layout.addWidget(QLabel("Frecuencia:"))
        self.backup_freq_spin = QSpinBox()
        self.backup_freq_spin.setRange(1, 168)  # 1 hora a 1 semana
        self.backup_freq_spin.setSuffix(" horas")
        backup_freq_layout.addWidget(self.backup_freq_spin)
        backup_freq_layout.addStretch()
        backup_layout.addLayout(backup_freq_layout)
        
        layout.addWidget(backup_group)
        
        # Configuración de interfaz
        ui_group = QGroupBox("🎨 Interfaz de Usuario")
        ui_layout = QVBoxLayout(ui_group)
        
        # Tema
        ui_layout.addWidget(QLabel("Tema:"))
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Claro", "Oscuro", "Automático"])
        ui_layout.addWidget(self.theme_combo)
        
        # Tamaño de fuente
        font_layout = QHBoxLayout()
        font_layout.addWidget(QLabel("Tamaño de fuente:"))
        self.font_size_spin = QSpinBox()
        self.font_size_spin.setRange(8, 16)
        self.font_size_spin.setSuffix(" pt")
        font_layout.addWidget(self.font_size_spin)
        font_layout.addStretch()
        ui_layout.addLayout(font_layout)
        
        layout.addWidget(ui_group)
        
        # Configuración de exportación
        export_group = QGroupBox("📄 Exportación")
        export_layout = QVBoxLayout(export_group)
        
        export_layout.addWidget(QLabel("Formato por defecto:"))
        self.export_format_combo = QComboBox()
        self.export_format_combo.addItems(["Texto (.txt)", "JSON (.json)", "CSV (.csv)"])
        export_layout.addWidget(self.export_format_combo)
        
        self.include_company_check = QCheckBox("Incluir nombre de empresa en reportes")
        export_layout.addWidget(self.include_company_check)
        
        layout.addWidget(export_group)
        
        # Botones
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        reset_btn = QPushButton("🔄 Restablecer")
        reset_btn.clicked.connect(self.reset_settings)
        button_layout.addWidget(reset_btn)
        
        cancel_btn = QPushButton("Cancelar")
        cancel_btn.clicked.connect(self.close)
        button_layout.addWidget(cancel_btn)
        
        save_btn = QPushButton("💾 Guardar")
        save_btn.clicked.connect(self.save_settings)
        save_btn.setDefault(True)
        button_layout.addWidget(save_btn)
        
        layout.addLayout(button_layout)
    
    def load_settings(self):
        """Cargar configuración guardada"""
        self.default_tech_edit.setText(self.settings.value("default_technician", ""))
        self.company_edit.setText(self.settings.value("company_name", ""))
        self.auto_backup_check.setChecked(self.settings.value("auto_backup", True, type=bool))
        self.backup_freq_spin.setValue(self.settings.value("backup_frequency", 24, type=int))
        
        theme = self.settings.value("theme", "Claro")
        index = self.theme_combo.findText(theme)
        if index >= 0:
            self.theme_combo.setCurrentIndex(index)
        
        self.font_size_spin.setValue(self.settings.value("font_size", 10, type=int))
        
        export_format = self.settings.value("export_format", "Texto (.txt)")
        index = self.export_format_combo.findText(export_format)
        if index >= 0:
            self.export_format_combo.setCurrentIndex(index)
        
        self.include_company_check.setChecked(self.settings.value("include_company", True, type=bool))
    
    def save_settings(self):
        """Guardar configuración"""
        self.settings.setValue("default_technician", self.default_tech_edit.text())
        self.settings.setValue("company_name", self.company_edit.text())
        self.settings.setValue("auto_backup", self.auto_backup_check.isChecked())
        self.settings.setValue("backup_frequency", self.backup_freq_spin.value())
        self.settings.setValue("theme", self.theme_combo.currentText())
        self.settings.setValue("font_size", self.font_size_spin.value())
        self.settings.setValue("export_format", self.export_format_combo.currentText())
        self.settings.setValue("include_company", self.include_company_check.isChecked())
        
        self.close()
    
    def reset_settings(self):
        """Restablecer configuración a valores por defecto"""
        self.default_tech_edit.clear()
        self.company_edit.clear()
        self.auto_backup_check.setChecked(True)
        self.backup_freq_spin.setValue(24)
        self.theme_combo.setCurrentIndex(0)
        self.font_size_spin.setValue(10)
        self.export_format_combo.setCurrentIndex(0)
        self.include_company_check.setChecked(True)

class DarkStyle:
    """Tema oscuro para la aplicación"""
    
    COLORS = {
        'primary': '#0078D4',
        'primary_dark': '#106EBE',
        'background': '#1E1E1E',
        'surface': '#2D2D30',
        'surface_variant': '#3E3E42',
        'on_surface': '#FFFFFF',
        'on_surface_variant': '#CCCCCC',
        'outline': '#5A5A5A',
        'shadow': 'rgba(0,0,0,0.3)'
    }
    
    @staticmethod
    def get_dark_style():
        """Obtener hoja de estilos para tema oscuro"""
        return f"""
        QMainWindow {{
            background-color: {DarkStyle.COLORS['background']};
            color: {DarkStyle.COLORS['on_surface']};
            font-family: 'Segoe UI', sans-serif;
        }}
        
        QWidget {{
            background-color: {DarkStyle.COLORS['background']};
            color: {DarkStyle.COLORS['on_surface']};
        }}
        
        QPushButton.primary {{
            background-color: {DarkStyle.COLORS['primary']};
            border: none;
            color: white;
            font-weight: 600;
            font-size: 14px;
            border-radius: 6px;
            padding: 10px 20px;
            min-height: 36px;
        }}
        
        QPushButton.primary:hover {{
            background-color: {DarkStyle.COLORS['primary_dark']};
        }}
        
        QPushButton.secondary {{
            background-color: {DarkStyle.COLORS['surface']};
            border: 2px solid {DarkStyle.COLORS['outline']};
            color: {DarkStyle.COLORS['on_surface']};
            font-weight: 500;
            font-size: 14px;
            border-radius: 6px;
            padding: 8px 16px;
            min-height: 36px;
        }}
        
        QPushButton.secondary:hover {{
            background-color: {DarkStyle.COLORS['surface_variant']};
            border-color: {DarkStyle.COLORS['primary']};
        }}
        
        QLineEdit, QTextEdit {{
            background-color: {DarkStyle.COLORS['surface']};
            border: 2px solid {DarkStyle.COLORS['outline']};
            border-radius: 6px;
            padding: 8px 12px;
            font-size: 14px;
            color: {DarkStyle.COLORS['on_surface']};
        }}
        
        QLineEdit:focus, QTextEdit:focus {{
            border-color: {DarkStyle.COLORS['primary']};
        }}
        
        QComboBox {{
            background-color: {DarkStyle.COLORS['surface']};
            border: 2px solid {DarkStyle.COLORS['outline']};
            border-radius: 6px;
            padding: 8px 12px;
            font-size: 14px;
            color: {DarkStyle.COLORS['on_surface']};
        }}
        
        QTableWidget {{
            background-color: {DarkStyle.COLORS['surface']};
            border: 1px solid {DarkStyle.COLORS['outline']};
            border-radius: 8px;
            gridline-color: {DarkStyle.COLORS['outline']};
            color: {DarkStyle.COLORS['on_surface']};
        }}
        
        QTableWidget::item:selected {{
            background-color: {DarkStyle.COLORS['primary']};
            color: white;
        }}
        
        QHeaderView::section {{
            background-color: {DarkStyle.COLORS['surface_variant']};
            border: none;
            border-bottom: 2px solid {DarkStyle.COLORS['primary']};
            padding: 12px 8px;
            font-weight: 600;
            color: {DarkStyle.COLORS['on_surface']};
        }}
        
        QGroupBox {{
            font-weight: 600;
            font-size: 16px;
            color: {DarkStyle.COLORS['on_surface']};
            border: 2px solid {DarkStyle.COLORS['outline']};
            border-radius: 8px;
            margin: 16px 0px;
            padding-top: 16px;
            background-color: {DarkStyle.COLORS['surface']};
        }}
        
        QFrame {{
            background-color: {DarkStyle.COLORS['surface']};
        }}
        """

class StatsWidget(QWidget):
    """Widget de estadísticas mejorado"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
    
    def setup_ui(self):
        """Configurar interfaz del widget de estadísticas"""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 12, 16, 12)
        
        # Frame contenedor
        frame = QFrame()
        frame.setFrameStyle(QFrame.Shape.StyledPanel)
        frame_layout = QHBoxLayout(frame)
        
        # Estadísticas
        self.total_label = self.create_stat_label("📊", "0", "Total")
        self.pending_label = self.create_stat_label("🔄", "0", "Pendientes")
        self.progress_label = self.create_stat_label("⚙️", "0", "En Progreso")
        self.completed_label = self.create_stat_label("✅", "0", "Completados")
        self.critical_label = self.create_stat_label("🚨", "0", "Críticos")
        
        frame_layout.addWidget(self.total_label)
        frame_layout.addWidget(self.create_separator())
        frame_layout.addWidget(self.pending_label)
        frame_layout.addWidget(self.create_separator())
        frame_layout.addWidget(self.progress_label)
        frame_layout.addWidget(self.create_separator())
        frame_layout.addWidget(self.completed_label)
        frame_layout.addWidget(self.create_separator())
        frame_layout.addWidget(self.critical_label)
        frame_layout.addStretch()
        
        layout.addWidget(frame)
    
    def create_stat_label(self, icon, value, label):
        """Crear etiqueta de estadística"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(4)
        
        # Ícono y valor
        top_layout = QHBoxLayout()
        top_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        icon_label = QLabel(icon)
        icon_label.setFont(QFont("Segoe UI", 16))
        
        value_label = QLabel(value)
        value_label.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        value_label.setObjectName(f"{label.lower()}_value")
        
        top_layout.addWidget(icon_label)
        top_layout.addWidget(value_label)
        
        # Etiqueta
        label_widget = QLabel(label)
        label_widget.setFont(QFont("Segoe UI", 10))
        label_widget.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        layout.addLayout(top_layout)
        layout.addWidget(label_widget)
        
        return widget
    
    def create_separator(self):
        """Crear separador vertical"""
        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.VLine)
        separator.setFrameShadow(QFrame.Shadow.Sunken)
        return separator
    
    def update_stats(self, tickets):
        """Actualizar estadísticas"""
        total = len(tickets)
        pending = len([t for t in tickets if t.get('estado') == 'Pendiente'])
        progress = len([t for t in tickets if t.get('estado') == 'En Progreso'])
        completed = len([t for t in tickets if t.get('estado') == 'Completado'])
        critical = len([t for t in tickets if t.get('prioridad') == 'Crítica'])
        
        # Actualizar valores
        self.findChild(QLabel, "total_value").setText(str(total))
        self.findChild(QLabel, "pendientes_value").setText(str(pending))
        self.findChild(QLabel, "en_value").setText(str(progress))  # "en progreso" -> "en"
        self.findChild(QLabel, "completados_value").setText(str(completed))
        self.findChild(QLabel, "críticos_value").setText(str(critical))

class NotificationManager:
    """Gestor de notificaciones y recordatorios"""
    
    @staticmethod
    def show_reminder(parent, message, title="Recordatorio"):
        """Mostrar recordatorio"""
        from PyQt6.QtWidgets import QMessageBox
        
        msg = QMessageBox(parent)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.setIcon(QMessageBox.Icon.Information)
        msg.exec()
    
    @staticmethod
    def check_pending_tickets(tickets):
        """Verificar tickets pendientes antiguos"""
        from datetime import datetime, timedelta
        
        old_tickets = []
        now = datetime.now()
        
        for ticket in tickets:
            if ticket.get('estado') != 'Pendiente':
                continue
            
            try:
                created = datetime.strptime(ticket.get('fecha_creacion', ''), "%Y-%m-%d %H:%M")
                if now - created > timedelta(days=2):  # Más de 2 días
                    old_tickets.append(ticket)
            except:
                continue
        
        return old_tickets