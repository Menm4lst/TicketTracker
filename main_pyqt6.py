#!/usr/bin/env python3
"""
TicketTracker PyQt6 - Aplicación moderna para registrar tickets de soporte técnico
Desarrollado para técnicos de PC con diseño visual mejorado para Windows 11
"""

import sys
import json
import os
from datetime import datetime
from typing import List, Dict, Optional
import uuid

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QGridLayout, QPushButton, QLabel, QLineEdit, QTextEdit, QComboBox,
    QTableWidget, QTableWidgetItem, QHeaderView, QSplitter, QFrame,
    QDialog, QDialogButtonBox, QMessageBox, QFileDialog, QStatusBar,
    QGroupBox, QScrollArea, QTabWidget, QSpacerItem, QSizePolicy
)
from PyQt6.QtCore import Qt, QTimer, QSize, pyqtSignal, QThread
from PyQt6.QtGui import (
    QFont, QPalette, QColor, QPixmap, QIcon, QLinearGradient, 
    QPainter, QPen, QBrush, QAction
)
from premium_theme import PremiumDarkTheme, PremiumIcons
from improved_dialog import ImprovedTicketDialog




class TicketTracker(QMainWindow):
    """Aplicación principal TicketTracker con PyQt6"""
    
    def __init__(self):
        super().__init__()
        self.tickets = []
        self.data_file = "tickets.json"
        self.setup_ui()
        self.load_tickets()
        self.update_table()
        
    def setup_ui(self):
        """Configurar interfaz principal"""
        self.setWindowTitle("TicketTracker - Gestión Profesional de Tickets")
        self.setGeometry(100, 100, 1200, 800)
        self.setMinimumSize(900, 600)
        
        # Crear barra de menú
        self.create_menu_bar()
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        self.create_header(main_layout)
        
        # Toolbar de acciones
        self.create_toolbar(main_layout)
        
        # Búsqueda y filtros
        self.create_search_section(main_layout)
        
        # Tabla de tickets
        self.create_tickets_table(main_layout)
        
        # Barra de estado
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Listo")
        
        # Aplicar estilos premium
        self.setStyleSheet(PremiumDarkTheme.get_premium_style())
    
    def create_header(self, layout):
        """Crear header de la aplicación"""
        header_layout = QHBoxLayout()
        
        # Títulos
        title_layout = QVBoxLayout()
        
        title = QLabel("🎯 TicketTracker")
        title.setProperty("class", "title")
        title_layout.addWidget(title)
        
        subtitle = QLabel("Control total de tickets técnicos • Productividad sin olvidos")
        subtitle.setProperty("class", "subtitle")
        title_layout.addWidget(subtitle)
        
        header_layout.addLayout(title_layout)
        header_layout.addStretch()
        
        # Stats rápidas
        stats_icon = PremiumIcons.get_icon('stats')
        self.stats_label = QLabel(f"{stats_icon} 0 tickets")
        self.stats_label.setProperty("class", "subtitle")
        header_layout.addWidget(self.stats_label)
        
        layout.addLayout(header_layout)
    
    def create_menu_bar(self):
        """Crear barra de menú con opciones"""
        menubar = self.menuBar()
        
        # Menú Archivo
        file_menu = menubar.addMenu("📁 Archivo")
        
        new_action = QAction("🎫 Nuevo Ticket", self)
        new_action.setShortcut("Ctrl+N")
        new_action.triggered.connect(self.new_ticket)
        file_menu.addAction(new_action)
        
        file_menu.addSeparator()
        
        export_action = QAction("📤 Exportar Tickets", self)
        export_action.setShortcut("Ctrl+E")
        export_action.triggered.connect(self.export_tickets)
        file_menu.addAction(export_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("🚪 Salir", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Menú Edición
        edit_menu = menubar.addMenu("✏️ Edición")
        
        edit_action = QAction("📝 Editar Ticket", self)
        edit_action.setShortcut("Ctrl+E")
        edit_action.triggered.connect(self.edit_ticket)
        edit_menu.addAction(edit_action)
        
        delete_action = QAction("🗑️ Eliminar Ticket", self)
        delete_action.setShortcut("Delete")
        delete_action.triggered.connect(self.delete_ticket)
        edit_menu.addAction(delete_action)
        
        # Menú Herramientas
        tools_menu = menubar.addMenu("🔧 Herramientas")
        
        stats_action = QAction("📊 Estadísticas", self)
        stats_action.triggered.connect(self.show_statistics)
        tools_menu.addAction(stats_action)
        
        backup_action = QAction("💾 Crear Backup", self)
        backup_action.triggered.connect(self.create_backup)
        tools_menu.addAction(backup_action)
        
        # Menú Ayuda
        help_menu = menubar.addMenu("❓ Ayuda")
        
        about_action = QAction("👨‍💻 Acerca de", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
        contact_action = QAction("📧 Contactar Desarrollador", self)
        contact_action.triggered.connect(self.show_contact)
        help_menu.addAction(contact_action)
        
        docs_action = QAction("📖 Documentación", self)
        docs_action.triggered.connect(self.show_documentation)
        help_menu.addAction(docs_action)
    
    def create_toolbar(self, layout):
        """Crear toolbar de acciones"""
        toolbar_frame = QFrame()
        toolbar_frame.setFrameStyle(QFrame.Shape.StyledPanel)
        toolbar_layout = QHBoxLayout(toolbar_frame)
        toolbar_layout.setContentsMargins(16, 12, 16, 12)
        
        # Botón nuevo ticket
        new_icon = PremiumIcons.get_icon('new_ticket')
        new_btn = QPushButton(f"{new_icon} Nuevo Ticket")
        new_btn.setProperty("class", "primary")
        new_btn.clicked.connect(self.new_ticket)
        toolbar_layout.addWidget(new_btn)
        
        # Botón editar
        edit_icon = PremiumIcons.get_icon('edit')
        edit_btn = QPushButton(f"{edit_icon} Editar")
        edit_btn.setProperty("class", "secondary")
        edit_btn.clicked.connect(self.edit_ticket)
        toolbar_layout.addWidget(edit_btn)
        
        # Botón eliminar
        delete_icon = PremiumIcons.get_icon('delete')
        delete_btn = QPushButton(f"{delete_icon} Eliminar")
        delete_btn.setProperty("class", "danger")
        delete_btn.clicked.connect(self.delete_ticket)
        toolbar_layout.addWidget(delete_btn)
        
        toolbar_layout.addStretch()
        
        # Botón exportar
        export_icon = PremiumIcons.get_icon('export')
        export_btn = QPushButton(f"{export_icon} Exportar")
        export_btn.setProperty("class", "secondary")
        export_btn.clicked.connect(self.export_tickets)
        toolbar_layout.addWidget(export_btn)
        
        # Botón configuración
        config_icon = PremiumIcons.get_icon('config')
        config_btn = QPushButton(f"{config_icon} Config")
        config_btn.setProperty("class", "secondary")
        toolbar_layout.addWidget(config_btn)
        
        layout.addWidget(toolbar_frame)
    
    def create_search_section(self, layout):
        """Crear sección de búsqueda y filtros"""
        search_frame = QFrame()
        search_frame.setFrameStyle(QFrame.Shape.StyledPanel)
        search_layout = QHBoxLayout(search_frame)
        search_layout.setContentsMargins(16, 12, 16, 12)
        
        # Búsqueda
        search_icon = PremiumIcons.get_icon('search')
        search_layout.addWidget(QLabel(search_icon))
        
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("Buscar por cliente, problema, descripción...")
        self.search_edit.textChanged.connect(self.filter_tickets)
        search_layout.addWidget(self.search_edit)
        
        # Filtro por estado
        filter_icon = PremiumIcons.get_icon('filter')
        search_layout.addWidget(QLabel(f"{filter_icon} Estado:"))
        self.status_filter = QComboBox()
        self.status_filter.addItems(["Todos", "Pendiente", "En Progreso", "Completado"])
        self.status_filter.currentTextChanged.connect(self.filter_tickets)
        search_layout.addWidget(self.status_filter)
        
        # Filtro por prioridad
        priority_icon = PremiumIcons.get_icon('priority')
        search_layout.addWidget(QLabel(f"{priority_icon} Prioridad:"))
        self.priority_filter = QComboBox()
        self.priority_filter.addItems(["Todas", "Crítica", "Alta", "Media", "Baja"])
        self.priority_filter.currentTextChanged.connect(self.filter_tickets)
        search_layout.addWidget(self.priority_filter)
        
        layout.addWidget(search_frame)
    
    def create_tickets_table(self, layout):
        """Crear tabla de tickets"""
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "ID", "Cliente", "Problema", "Estado", "Prioridad", "Fecha", "Técnico"
        ])
        
        # Configurar tabla
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)  # ID
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)          # Cliente
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)          # Problema
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents) # Estado
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents) # Prioridad
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents) # Fecha
        header.setSectionResizeMode(6, QHeaderView.ResizeMode.ResizeToContents) # Técnico
        
        # Configurar comportamiento
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setAlternatingRowColors(True)
        self.table.doubleClicked.connect(self.edit_ticket)
        
        layout.addWidget(self.table)
    
    def new_ticket(self):
        """Crear nuevo ticket"""
        dialog = ImprovedTicketDialog(self)
        dialog.ticket_saved.connect(self.on_ticket_saved)
        dialog.exec()
    
    def edit_ticket(self):
        """Editar ticket seleccionado"""
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Selección", "Por favor seleccione un ticket para editar")
            return
        
        ticket_id = self.table.item(current_row, 0).text()
        ticket = next((t for t in self.tickets if t['id'] == ticket_id), None)
        
        if not ticket:
            QMessageBox.critical(self, "Error", "No se encontró el ticket seleccionado")
            return
        
        dialog = ImprovedTicketDialog(self, ticket)
        dialog.ticket_saved.connect(lambda data: self.on_ticket_edited(ticket, data))
        dialog.exec()
    
    def delete_ticket(self):
        """Eliminar ticket seleccionado"""
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Selección", "Por favor seleccione un ticket para eliminar")
            return
        
        ticket_id = self.table.item(current_row, 0).text()
        
        reply = QMessageBox.question(
            self, 
            "Confirmar eliminación",
            f"¿Está seguro de que desea eliminar el ticket {ticket_id}?\n\nEsta acción no se puede deshacer.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.tickets = [t for t in self.tickets if t['id'] != ticket_id]
            self.save_tickets()
            self.update_table()
            self.update_stats()
            delete_icon = PremiumIcons.get_icon('delete')
            self.status_bar.showMessage(f"{delete_icon} Ticket {ticket_id} eliminado", 3000)
    
    def export_tickets(self):
        """Exportar tickets"""
        if not self.tickets:
            QMessageBox.information(self, "Exportar", "No hay tickets para exportar")
            return
        
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Exportar Tickets",
            f"tickets_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            "Archivos de texto (*.txt);;Archivos JSON (*.json);;Todos los archivos (*.*)"
        )
        
        if file_path:
            try:
                if file_path.endswith('.json'):
                    with open(file_path, 'w', encoding='utf-8') as f:
                        json.dump(self.tickets, f, indent=2, ensure_ascii=False)
                else:
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write("🎯 REPORTE DE TICKETS - TICKET TRACKER\n")
                        f.write("=" * 60 + "\n\n")
                        f.write(f"📅 Fecha del reporte: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
                        f.write(f"📊 Total de tickets: {len(self.tickets)}\n\n")
                        
                        # Resumen por estado
                        estados = {}
                        for ticket in self.tickets:
                            estado = ticket.get('estado', 'Sin estado')
                            estados[estado] = estados.get(estado, 0) + 1
                        
                        f.write("📈 RESUMEN POR ESTADO:\n")
                        for estado, count in estados.items():
                            f.write(f"  • {estado}: {count} tickets\n")
                        f.write("\n" + "=" * 60 + "\n\n")
                        
                        # Detalles de tickets
                        for i, ticket in enumerate(self.tickets, 1):
                            f.write(f"🎫 TICKET #{i} - ID: {ticket.get('id', 'N/A')}\n")
                            f.write("-" * 40 + "\n")
                            f.write(f"👤 Cliente: {ticket.get('cliente', 'N/A')}\n")
                            f.write(f"🔧 Problema: {ticket.get('problema', 'N/A')}\n")
                            f.write(f"📊 Estado: {ticket.get('estado', 'N/A')}\n")
                            f.write(f"⚡ Prioridad: {ticket.get('prioridad', 'N/A')}\n")
                            f.write(f"👨‍💻 Técnico: {ticket.get('tecnico', 'N/A')}\n")
                            f.write(f"📅 Creado: {ticket.get('fecha_creacion', 'N/A')}\n")
                            
                            if ticket.get('fecha_modificacion') != ticket.get('fecha_creacion'):
                                f.write(f"📝 Modificado: {ticket.get('fecha_modificacion', 'N/A')}\n")
                            
                            f.write(f"\n📋 Descripción:\n{ticket.get('descripcion', 'Sin descripción')}\n")
                            
                            if ticket.get('solucion'):
                                f.write(f"\n✅ Solución:\n{ticket.get('solucion')}\n")
                            
                            f.write("\n" + "=" * 60 + "\n\n")
                
                success_icon = PremiumIcons.get_icon('success')
                export_icon = PremiumIcons.get_icon('export')
                QMessageBox.information(self, "Exportar", f"{success_icon} Tickets exportados exitosamente a:\n{file_path}")
                self.status_bar.showMessage(f"{export_icon} Exportación completada", 3000)
                
            except Exception as e:
                QMessageBox.critical(self, "Error", f"❌ Error al exportar tickets:\n{str(e)}")
    
    def filter_tickets(self):
        """Filtrar tickets según criterios de búsqueda"""
        search_text = self.search_edit.text().lower()
        status_filter = self.status_filter.currentText()
        priority_filter = self.priority_filter.currentText()
        
        filtered_tickets = []
        
        for ticket in self.tickets:
            # Filtro por texto
            if search_text:
                searchable = f"{ticket.get('cliente', '')} {ticket.get('problema', '')} {ticket.get('descripcion', '')} {ticket.get('tecnico', '')}".lower()
                if search_text not in searchable:
                    continue
            
            # Filtro por estado
            if status_filter != "Todos" and ticket.get('estado') != status_filter:
                continue
            
            # Filtro por prioridad
            if priority_filter != "Todas" and ticket.get('prioridad') != priority_filter:
                continue
            
            filtered_tickets.append(ticket)
        
        self.update_table(filtered_tickets)
    
    def update_table(self, tickets=None):
        """Actualizar tabla de tickets"""
        if tickets is None:
            tickets = self.tickets
        
        self.table.setRowCount(len(tickets))
        
        for row, ticket in enumerate(tickets):
            # ID
            id_item = QTableWidgetItem(ticket.get('id', ''))
            id_item.setFont(QFont("Consolas", 10, QFont.Weight.Bold))
            self.table.setItem(row, 0, id_item)
            
            # Cliente
            self.table.setItem(row, 1, QTableWidgetItem(ticket.get('cliente', '')))
            
            # Problema (truncado)
            problema = ticket.get('problema', '')
            if len(problema) > 50:
                problema = problema[:47] + "..."
            self.table.setItem(row, 2, QTableWidgetItem(problema))
            
            # Estado con colores premium
            estado_item = QTableWidgetItem(ticket.get('estado', ''))
            estado = ticket.get('estado', '')
            if estado == 'Completado':
                estado_item.setBackground(QColor("#4CAF50"))  # Verde éxito
                estado_item.setForeground(QColor("#FFFFFF"))
            elif estado == 'En Progreso':
                estado_item.setBackground(QColor("#FF9800"))  # Naranja
                estado_item.setForeground(QColor("#FFFFFF"))
            elif estado == 'Pendiente':
                estado_item.setBackground(QColor("#F44336"))  # Rojo
                estado_item.setForeground(QColor("#FFFFFF"))
            self.table.setItem(row, 3, estado_item)
            
            # Prioridad con colores premium dorados
            prioridad_item = QTableWidgetItem(ticket.get('prioridad', ''))
            prioridad = ticket.get('prioridad', '')
            if prioridad == 'Crítica':
                prioridad_item.setBackground(QColor("#F44336"))  # Rojo crítico
                prioridad_item.setForeground(QColor("#FFFFFF"))
            elif prioridad == 'Alta':
                prioridad_item.setBackground(QColor("#FF9800"))  # Naranja alto
                prioridad_item.setForeground(QColor("#FFFFFF"))
            elif prioridad == 'Media':
                prioridad_item.setBackground(QColor("#FFD700"))  # Oro medio
                prioridad_item.setForeground(QColor("#1A1A1A"))
            elif prioridad == 'Baja':
                prioridad_item.setBackground(QColor("#2196F3"))  # Azul bajo
                prioridad_item.setForeground(QColor("#FFFFFF"))
            self.table.setItem(row, 4, prioridad_item)
            
            # Fecha (solo fecha, sin hora)
            fecha = ticket.get('fecha_creacion', '').split()[0] if ticket.get('fecha_creacion') else ''
            self.table.setItem(row, 5, QTableWidgetItem(fecha))
            
            # Técnico
            self.table.setItem(row, 6, QTableWidgetItem(ticket.get('tecnico', '')))
    
    def update_stats(self):
        """Actualizar estadísticas rápidas"""
        total = len(self.tickets)
        pendientes = len([t for t in self.tickets if t.get('estado') == 'Pendiente'])
        en_progreso = len([t for t in self.tickets if t.get('estado') == 'En Progreso'])
        completados = len([t for t in self.tickets if t.get('estado') == 'Completado'])
        
        stats_icon = PremiumIcons.get_icon('stats')
        self.stats_label.setText(f"{stats_icon} {total} tickets • 🔄 {pendientes} pendientes • ⚙️ {en_progreso} en progreso • ✅ {completados} completados")
    
    def load_tickets(self):
        """Cargar tickets desde archivo"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    self.tickets = json.load(f)
                self.update_stats()
                info_icon = PremiumIcons.get_icon('info')
                self.status_bar.showMessage(f"{info_icon} Cargados {len(self.tickets)} tickets", 3000)
            except Exception as e:
                QMessageBox.critical(self, "Error", f"❌ Error al cargar tickets:\n{str(e)}")
                self.tickets = []
        else:
            self.tickets = []
    
    def save_tickets(self):
        """Guardar tickets a archivo"""
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.tickets, f, indent=2, ensure_ascii=False)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"❌ Error al guardar tickets:\n{str(e)}")
    
    def on_ticket_saved(self, ticket_data):
        """Manejar la creación de un nuevo ticket"""
        ticket_data['id'] = str(uuid.uuid4())[:8].upper()
        ticket_data['fecha_creacion'] = datetime.now().strftime("%Y-%m-%d %H:%M")
        ticket_data['fecha_modificacion'] = ticket_data['fecha_creacion']
        
        self.tickets.append(ticket_data)
        self.save_tickets()
        self.update_table()
        self.update_stats()
        success_icon = PremiumIcons.get_icon('success')
        self.status_bar.showMessage(f"{success_icon} Ticket {ticket_data['id']} creado exitosamente", 3000)
    
    def on_ticket_edited(self, ticket, ticket_data):
        """Manejar la edición de un ticket existente"""
        ticket.update(ticket_data)
        ticket['fecha_modificacion'] = datetime.now().strftime("%Y-%m-%d %H:%M")
        
        self.save_tickets()
        self.update_table()
        success_icon = PremiumIcons.get_icon('success')
        self.status_bar.showMessage(f"{success_icon} Ticket {ticket['id']} actualizado exitosamente", 3000)
    
    def show_about(self):
        """Mostrar información del desarrollador"""
        about_text = """
        <div style='text-align: center; color: #FFD700; font-family: Segoe UI;'>
        <h2>🎯 TicketTracker</h2>
        <p style='color: #CCCCCC; font-size: 14px;'>Versión 2.0</p>
        <hr style='border: 1px solid #FFD700; margin: 20px 0;'>
        
        <h3 style='color: #FFD700;'>💼 Desarrollado por</h3>
        <p style='color: #FFFFFF; font-size: 16px; font-weight: bold;'>ANTWARE</p>
        <p style='color: #CCCCCC;'>Soluciones tecnológicas profesionales</p>
        
        <h3 style='color: #FFD700;'>🎯 Propósito</h3>
        <p style='color: #CCCCCC;'>Aplicación especializada para técnicos de PC que necesitan un sistema eficiente de gestión de tickets sin olvidos.</p>
        
        <h3 style='color: #FFD700;'>⚡ Características</h3>
        <p style='color: #CCCCCC;'>• Interfaz moderna con tema oscuro premium<br>
        • Gestión completa de tickets técnicos<br>
        • Exportación de datos en múltiples formatos<br>
        • Sistema de copiar y pegar optimizado<br>
        • Diseño pensado para productividad</p>
        
        <p style='color: #888888; font-size: 12px; margin-top: 30px;'>
        © 2024 ANTWARE - Todos los derechos reservados
        </p>
        </div>
        """
        
        msg = QMessageBox(self)
        msg.setWindowTitle("Acerca de TicketTracker")
        msg.setTextFormat(Qt.TextFormat.RichText)
        msg.setText(about_text)
        msg.setIcon(QMessageBox.Icon.Information)
        msg.exec()
    
    def show_contact(self):
        """Mostrar información de contacto"""
        contact_text = """
        <div style='text-align: center; color: #FFD700; font-family: Segoe UI;'>
        <h2>📧 Contactar Desarrollador</h2>
        <hr style='border: 1px solid #FFD700; margin: 20px 0;'>
        
        <h3 style='color: #FFD700;'>👨‍💻 ANTWARE</h3>
        <p style='color: #CCCCCC;'>Desarrollador especializado en soluciones tecnológicas para empresas y profesionales.</p>
        
        <h3 style='color: #FFD700;'>💡 Servicios</h3>
        <p style='color: #CCCCCC;'>
        • Desarrollo de aplicaciones personalizadas<br>
        • Automatización de procesos<br>
        • Soluciones de gestión empresarial<br>
        • Consultoría tecnológica<br>
        • Soporte técnico especializado
        </p>
        
        <h3 style='color: #FFD700;'>📞 Contacto</h3>
        <p style='color: #FFFFFF;'>¿Necesitas una solución personalizada?</p>
        <p style='color: #CCCCCC;'>Escríbeme para consultas sobre desarrollo,<br>
        customización o nuevas funcionalidades.</p>
        
        <p style='color: #888888; font-size: 12px; margin-top: 20px;'>
        Respuesta garantizada en menos de 24 horas
        </p>
        </div>
        """
        
        msg = QMessageBox(self)
        msg.setWindowTitle("Contacto - ANTWARE")
        msg.setTextFormat(Qt.TextFormat.RichText)
        msg.setText(contact_text)
        msg.setIcon(QMessageBox.Icon.Information)
        msg.exec()
    
    def show_documentation(self):
        """Mostrar documentación de uso"""
        docs_text = """
        <div style='color: #CCCCCC; font-family: Segoe UI;'>
        <h2 style='color: #FFD700; text-align: center;'>📖 Guía de Usuario</h2>
        <hr style='border: 1px solid #FFD700; margin: 20px 0;'>
        
        <h3 style='color: #FFD700;'>🎫 Crear Nuevo Ticket</h3>
        <p>• Haz clic en "Nuevo Ticket" o usa Ctrl+N<br>
        • Completa la información del cliente y problema<br>
        • Asigna prioridad y técnico responsable</p>
        
        <h3 style='color: #FFD700;'>✏️ Editar Tickets</h3>
        <p>• Doble clic en cualquier ticket de la lista<br>
        • Usa el diálogo con pestañas para ver toda la información<br>
        • Aprovecha las opciones de copiar para sistemas externos</p>
        
        <h3 style='color: #FFD700;'>📤 Exportar Datos</h3>
        <p>• Menú Archivo → Exportar Tickets<br>
        • Formatos disponibles: TXT y JSON<br>
        • Incluye estadísticas y resumen automático</p>
        
        <h3 style='color: #FFD700;'>⌨️ Atajos de Teclado</h3>
        <p>• Ctrl+N: Nuevo ticket<br>
        • Ctrl+E: Exportar<br>
        • Delete: Eliminar ticket seleccionado<br>
        • Ctrl+Q: Salir</p>
        
        <h3 style='color: #FFD700;'>💡 Consejos</h3>
        <p>• Los datos se guardan automáticamente<br>
        • Usa descripciones detalladas para mejor seguimiento<br>
        • El sistema crea backups automáticos</p>
        </div>
        """
        
        msg = QMessageBox(self)
        msg.setWindowTitle("Documentación - TicketTracker")
        msg.setTextFormat(Qt.TextFormat.RichText)
        msg.setText(docs_text)
        msg.setIcon(QMessageBox.Icon.Information)
        msg.exec()
    
    def show_statistics(self):
        """Mostrar estadísticas detalladas"""
        if not self.tickets:
            QMessageBox.information(self, "Estadísticas", "No hay tickets para analizar")
            return
        
        # Calcular estadísticas
        total = len(self.tickets)
        pending = len([t for t in self.tickets if t.get('estado') == 'Pendiente'])
        in_progress = len([t for t in self.tickets if t.get('estado') == 'En Progreso'])
        completed = len([t for t in self.tickets if t.get('estado') == 'Completado'])
        
        # Prioridades
        critical = len([t for t in self.tickets if t.get('prioridad') == 'Crítica'])
        high = len([t for t in self.tickets if t.get('prioridad') == 'Alta'])
        medium = len([t for t in self.tickets if t.get('prioridad') == 'Media'])
        low = len([t for t in self.tickets if t.get('prioridad') == 'Baja'])
        
        # Técnicos más activos
        technicians = {}
        for ticket in self.tickets:
            tech = ticket.get('tecnico', 'Sin asignar')
            if tech:
                technicians[tech] = technicians.get(tech, 0) + 1
        
        top_tech = max(technicians.items(), key=lambda x: x[1]) if technicians else ("N/A", 0)
        
        stats_text = f"""
        <div style='color: #CCCCCC; font-family: Segoe UI;'>
        <h2 style='color: #FFD700; text-align: center;'>📊 Estadísticas del Sistema</h2>
        <hr style='border: 1px solid #FFD700; margin: 20px 0;'>
        
        <h3 style='color: #FFD700;'>📈 Resumen General</h3>
        <p><strong>Total de Tickets:</strong> {total}</p>
        
        <h3 style='color: #FFD700;'>🔄 Estados</h3>
        <p>⏳ <strong>Pendientes:</strong> {pending} ({pending/total*100:.1f}%)<br>
        🔄 <strong>En Progreso:</strong> {in_progress} ({in_progress/total*100:.1f}%)<br>
        ✅ <strong>Completados:</strong> {completed} ({completed/total*100:.1f}%)</p>
        
        <h3 style='color: #FFD700;'>⚡ Prioridades</h3>
        <p>🔴 <strong>Crítica:</strong> {critical}<br>
        🟠 <strong>Alta:</strong> {high}<br>
        🟡 <strong>Media:</strong> {medium}<br>
        🟢 <strong>Baja:</strong> {low}</p>
        
        <h3 style='color: #FFD700;'>👨‍💻 Técnico Más Activo</h3>
        <p><strong>{top_tech[0]}:</strong> {top_tech[1]} tickets</p>
        
        <p style='color: #888888; font-size: 12px; margin-top: 20px;'>
        Estadísticas generadas: {datetime.now().strftime('%d/%m/%Y %H:%M')}
        </p>
        </div>
        """
        
        msg = QMessageBox(self)
        msg.setWindowTitle("Estadísticas - TicketTracker")
        msg.setTextFormat(Qt.TextFormat.RichText)
        msg.setText(stats_text)
        msg.setIcon(QMessageBox.Icon.Information)
        msg.exec()
    
    def create_backup(self):
        """Crear backup manual de los datos"""
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            backup_file = f"tickets_backup_{timestamp}.json"
            
            with open(backup_file, 'w', encoding='utf-8') as f:
                json.dump(self.tickets, f, indent=2, ensure_ascii=False)
            
            backup_icon = PremiumIcons.get_icon('success')
            QMessageBox.information(
                self, 
                "Backup Creado", 
                f"{backup_icon} Backup creado exitosamente:\n{backup_file}"
            )
            self.status_bar.showMessage(f"💾 Backup creado: {backup_file}", 5000)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error creando backup: {str(e)}")

    def closeEvent(self, event):
        """Manejar cierre de aplicación"""
        self.save_tickets()
        event.accept()

def main():
    """Función principal"""
    app = QApplication(sys.argv)
    
    # Configurar aplicación
    app.setApplicationName("TicketTracker")
    app.setApplicationVersion("2.0")
    app.setOrganizationName("ANTWARE Solutions")
    
    # Configurar fuente por defecto
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    # Crear y mostrar ventana principal
    window = TicketTracker()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()