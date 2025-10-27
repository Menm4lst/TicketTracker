"""
Configuración y utilidades para TicketTracker
"""

import os
import json
from datetime import datetime
from typing import Dict, Any

class Config:
    """Configuración de la aplicación"""
    
    # Archivos de datos
    DATA_FILE = "tickets.json"
    CONFIG_FILE = "config.json"
    
    # Configuración por defecto
    DEFAULT_CONFIG = {
        "window_geometry": "1000x700",
        "theme": "light",
        "auto_backup": True,
        "backup_frequency": 24,  # horas
        "default_technician": "",
        "company_name": "",
        "export_format": "txt"
    }
    
    # Estados válidos
    VALID_STATES = ["Pendiente", "En Progreso", "Completado"]
    
    # Prioridades válidas
    VALID_PRIORITIES = ["Baja", "Media", "Alta", "Crítica"]
    
    @classmethod
    def load_config(cls) -> Dict[str, Any]:
        """Cargar configuración desde archivo"""
        if os.path.exists(cls.CONFIG_FILE):
            try:
                with open(cls.CONFIG_FILE, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                # Fusionar con configuración por defecto
                result = cls.DEFAULT_CONFIG.copy()
                result.update(config)
                return result
            except Exception:
                pass
        return cls.DEFAULT_CONFIG.copy()
    
    @classmethod
    def save_config(cls, config: Dict[str, Any]):
        """Guardar configuración a archivo"""
        try:
            with open(cls.CONFIG_FILE, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
        except Exception:
            pass

class BackupManager:
    """Gestor de respaldos automáticos"""
    
    BACKUP_DIR = "backups"
    
    @classmethod
    def create_backup(cls, tickets_file: str = None):
        """Crear respaldo de tickets"""
        if tickets_file is None:
            tickets_file = Config.DATA_FILE
        
        if not os.path.exists(tickets_file):
            return False
        
        # Crear directorio de respaldos
        os.makedirs(cls.BACKUP_DIR, exist_ok=True)
        
        # Nombre del archivo de respaldo
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"tickets_backup_{timestamp}.json"
        backup_path = os.path.join(cls.BACKUP_DIR, backup_filename)
        
        try:
            # Copiar archivo
            with open(tickets_file, 'r', encoding='utf-8') as src:
                with open(backup_path, 'w', encoding='utf-8') as dst:
                    dst.write(src.read())
            
            # Limpiar respaldos antiguos (mantener últimos 10)
            cls._cleanup_old_backups()
            return True
            
        except Exception:
            return False
    
    @classmethod
    def _cleanup_old_backups(cls, keep_count: int = 10):
        """Limpiar respaldos antiguos"""
        try:
            if not os.path.exists(cls.BACKUP_DIR):
                return
            
            # Obtener lista de archivos de respaldo
            backup_files = []
            for filename in os.listdir(cls.BACKUP_DIR):
                if filename.startswith("tickets_backup_") and filename.endswith(".json"):
                    filepath = os.path.join(cls.BACKUP_DIR, filename)
                    mtime = os.path.getmtime(filepath)
                    backup_files.append((mtime, filepath))
            
            # Ordenar por fecha (más reciente primero)
            backup_files.sort(reverse=True)
            
            # Eliminar archivos antiguos
            for _, filepath in backup_files[keep_count:]:
                try:
                    os.remove(filepath)
                except Exception:
                    pass
                    
        except Exception:
            pass

class TicketValidator:
    """Validador de datos de tickets"""
    
    @staticmethod
    def validate_ticket(ticket: Dict[str, Any]) -> tuple[bool, str]:
        """Validar datos de ticket"""
        
        # Campos obligatorios
        required_fields = ['cliente', 'problema']
        for field in required_fields:
            if not ticket.get(field, '').strip():
                return False, f"El campo '{field}' es obligatorio"
        
        # Validar estado
        estado = ticket.get('estado', '')
        if estado and estado not in Config.VALID_STATES:
            return False, f"Estado inválido: {estado}"
        
        # Validar prioridad
        prioridad = ticket.get('prioridad', '')
        if prioridad and prioridad not in Config.VALID_PRIORITIES:
            return False, f"Prioridad inválida: {prioridad}"
        
        # Validar longitud de campos
        max_lengths = {
            'cliente': 200,
            'problema': 500,
            'descripcion': 2000,
            'tecnico': 100,
            'solucion': 2000
        }
        
        for field, max_length in max_lengths.items():
            value = ticket.get(field, '')
            if len(value) > max_length:
                return False, f"El campo '{field}' es demasiado largo (máximo {max_length} caracteres)"
        
        return True, ""

class DataExporter:
    """Exportador de datos en diferentes formatos"""
    
    @staticmethod
    def export_to_txt(tickets: list, filename: str, include_company: str = None) -> bool:
        """Exportar tickets a archivo de texto"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                # Encabezado
                f.write("REPORTE DE TICKETS - TICKET TRACKER\n")
                f.write("=" * 50 + "\n")
                
                if include_company:
                    f.write(f"Empresa: {include_company}\n")
                
                f.write(f"Fecha de reporte: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
                f.write(f"Total de tickets: {len(tickets)}\n\n")
                
                # Resumen por estado
                states_count = {}
                for ticket in tickets:
                    state = ticket.get('estado', 'Sin estado')
                    states_count[state] = states_count.get(state, 0) + 1
                
                f.write("RESUMEN POR ESTADO:\n")
                for state, count in states_count.items():
                    f.write(f"- {state}: {count}\n")
                f.write("\n" + "=" * 50 + "\n\n")
                
                # Detalles de tickets
                for i, ticket in enumerate(tickets, 1):
                    f.write(f"TICKET #{i} - ID: {ticket.get('id', 'N/A')}\n")
                    f.write("-" * 30 + "\n")
                    f.write(f"Cliente: {ticket.get('cliente', 'N/A')}\n")
                    f.write(f"Problema: {ticket.get('problema', 'N/A')}\n")
                    f.write(f"Estado: {ticket.get('estado', 'N/A')}\n")
                    f.write(f"Prioridad: {ticket.get('prioridad', 'N/A')}\n")
                    f.write(f"Técnico: {ticket.get('tecnico', 'N/A')}\n")
                    f.write(f"Fecha creación: {ticket.get('fecha_creacion', 'N/A')}\n")
                    
                    if ticket.get('fecha_modificacion') != ticket.get('fecha_creacion'):
                        f.write(f"Última modificación: {ticket.get('fecha_modificacion', 'N/A')}\n")
                    
                    f.write(f"\nDescripción:\n{ticket.get('descripcion', 'Sin descripción')}\n")
                    
                    if ticket.get('solucion'):
                        f.write(f"\nSolución aplicada:\n{ticket.get('solucion')}\n")
                    
                    f.write("\n" + "=" * 50 + "\n\n")
            
            return True
            
        except Exception:
            return False
    
    @staticmethod
    def export_to_csv(tickets: list, filename: str) -> bool:
        """Exportar tickets a formato CSV"""
        try:
            import csv
            
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                
                # Encabezados
                headers = ['ID', 'Cliente', 'Problema', 'Estado', 'Prioridad', 
                          'Técnico', 'Fecha Creación', 'Fecha Modificación',
                          'Descripción', 'Solución']
                writer.writerow(headers)
                
                # Datos
                for ticket in tickets:
                    row = [
                        ticket.get('id', ''),
                        ticket.get('cliente', ''),
                        ticket.get('problema', ''),
                        ticket.get('estado', ''),
                        ticket.get('prioridad', ''),
                        ticket.get('tecnico', ''),
                        ticket.get('fecha_creacion', ''),
                        ticket.get('fecha_modificacion', ''),
                        ticket.get('descripcion', ''),
                        ticket.get('solucion', '')
                    ]
                    writer.writerow(row)
            
            return True
            
        except Exception:
            return False

class Logger:
    """Logger simple para la aplicación"""
    
    LOG_FILE = "app.log"
    
    @classmethod
    def log(cls, level: str, message: str):
        """Escribir mensaje al log"""
        try:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_entry = f"[{timestamp}] {level.upper()}: {message}\n"
            
            with open(cls.LOG_FILE, 'a', encoding='utf-8') as f:
                f.write(log_entry)
                
        except Exception:
            pass
    
    @classmethod
    def info(cls, message: str):
        cls.log("INFO", message)
    
    @classmethod
    def error(cls, message: str):
        cls.log("ERROR", message)
    
    @classmethod
    def warning(cls, message: str):
        cls.log("WARNING", message)