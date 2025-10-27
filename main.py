#!/usr/bin/env python3
"""
TicketTracker - Aplicación para registrar tickets de soporte técnico
Desarrollado para técnicos de PC que necesitan llevar un control rápido de sus tareas
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
from datetime import datetime
from typing import List, Dict, Optional
import uuid

class TicketTracker:
    def __init__(self):
        self.root = tk.Tk()
        self.tickets: List[Dict] = []
        self.data_file = "tickets.json"
        
        self.setup_window()
        self.setup_styles()
        self.create_widgets()
        self.load_tickets()
        
    def setup_window(self):
        """Configurar la ventana principal"""
        self.root.title("TicketTracker - Gestor de Tickets Técnicos")
        self.root.geometry("1000x700")
        self.root.minsize(800, 600)
        
        # Configurar para Windows 11
        try:
            self.root.wm_attributes('-alpha', 0.98)  # Transparencia sutil
        except:
            pass
            
        # Centrar ventana
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() - self.root.winfo_width()) // 2
        y = (self.root.winfo_screenheight() - self.root.winfo_height()) // 2
        self.root.geometry(f"+{x}+{y}")
        
        # Ícono (opcional)
        try:
            self.root.iconbitmap("icon.ico")
        except:
            pass
    
    def setup_styles(self):
        """Configurar estilos modernos para Windows 11"""
        style = ttk.Style()
        
        # Colores modernos de Windows 11
        colors = {
            'bg': '#f3f3f3',
            'fg': '#1c1c1c',
            'accent': '#0078d4',
            'secondary': '#605e5c',
            'success': '#107c10',
            'warning': '#ff8c00',
            'danger': '#d13438'
        }
        
        # Configurar estilos
        style.theme_use('clam')
        
        # Frame principal
        style.configure('Main.TFrame', background=colors['bg'])
        
        # Botones
        style.configure('Accent.TButton', 
                       background=colors['accent'],
                       foreground='white',
                       borderwidth=0,
                       focuscolor='none')
        
        style.map('Accent.TButton',
                 background=[('active', '#106ebe')])
        
        # Labels
        style.configure('Title.TLabel',
                       background=colors['bg'],
                       foreground=colors['fg'],
                       font=('Segoe UI', 16, 'bold'))
        
        style.configure('Subtitle.TLabel',
                       background=colors['bg'],
                       foreground=colors['secondary'],
                       font=('Segoe UI', 10))
        
        self.root.configure(bg=colors['bg'])
    
    def create_widgets(self):
        """Crear todos los widgets de la interfaz"""
        # Frame principal
        main_frame = ttk.Frame(self.root, style='Main.TFrame')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Título
        title_frame = ttk.Frame(main_frame, style='Main.TFrame')
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(title_frame, text="TicketTracker", style='Title.TLabel').pack(side=tk.LEFT)
        ttk.Label(title_frame, text="Gestor de tickets para técnicos de PC", 
                 style='Subtitle.TLabel').pack(side=tk.LEFT, padx=(10, 0))
        
        # Frame para botones de acción
        button_frame = ttk.Frame(main_frame, style='Main.TFrame')
        button_frame.pack(fill=tk.X, pady=(0, 15))
        
        ttk.Button(button_frame, text="➕ Nuevo Ticket", style='Accent.TButton',
                  command=self.new_ticket_dialog).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(button_frame, text="✏️ Editar", 
                  command=self.edit_ticket).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(button_frame, text="🗑️ Eliminar", 
                  command=self.delete_ticket).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(button_frame, text="📄 Exportar", 
                  command=self.export_tickets).pack(side=tk.LEFT, padx=(0, 10))
        
        # Barra de búsqueda
        search_frame = ttk.Frame(main_frame, style='Main.TFrame')
        search_frame.pack(fill=tk.X, pady=(0, 15))
        
        ttk.Label(search_frame, text="🔍 Buscar:", style='Subtitle.TLabel').pack(side=tk.LEFT, padx=(0, 5))
        
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.filter_tickets)
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side=tk.LEFT, padx=(0, 10))
        
        # Filtro por estado
        ttk.Label(search_frame, text="Estado:", style='Subtitle.TLabel').pack(side=tk.LEFT, padx=(10, 5))
        self.status_filter = ttk.Combobox(search_frame, values=["Todos", "Pendiente", "En Progreso", "Completado"], 
                                         state="readonly", width=12)
        self.status_filter.set("Todos")
        self.status_filter.bind('<<ComboboxSelected>>', lambda e: self.filter_tickets())
        self.status_filter.pack(side=tk.LEFT)
        
        # Lista de tickets
        self.create_ticket_list(main_frame)
        
        # Barra de estado
        self.status_bar = ttk.Label(main_frame, text="Listo", style='Subtitle.TLabel')
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X, pady=(10, 0))
    
    def create_ticket_list(self, parent):
        """Crear la lista de tickets con Treeview"""
        # Frame para la lista
        list_frame = ttk.Frame(parent, style='Main.TFrame')
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        # Configurar Treeview
        columns = ('ID', 'Cliente', 'Problema', 'Estado', 'Prioridad', 'Fecha', 'Técnico')
        self.tree = ttk.Treeview(list_frame, columns=columns, show='tree headings', height=15)
        
        # Configurar columnas
        self.tree.heading('#0', text='', anchor=tk.W)
        self.tree.column('#0', width=0, stretch=False)
        
        column_widths = {'ID': 80, 'Cliente': 150, 'Problema': 250, 'Estado': 100, 
                        'Prioridad': 80, 'Fecha': 100, 'Técnico': 120}
        
        for col in columns:
            self.tree.heading(col, text=col, anchor=tk.W)
            self.tree.column(col, width=column_widths.get(col, 100), minwidth=50)
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(list_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Pack widgets
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Eventos
        self.tree.bind('<Double-1>', lambda e: self.edit_ticket())
        self.tree.bind('<Return>', lambda e: self.edit_ticket())
    
    def new_ticket_dialog(self):
        """Abrir diálogo para crear nuevo ticket"""
        dialog = TicketDialog(self.root, title="Nuevo Ticket")
        if dialog.result:
            ticket = dialog.result
            ticket['id'] = str(uuid.uuid4())[:8]
            ticket['fecha_creacion'] = datetime.now().strftime("%Y-%m-%d %H:%M")
            ticket['fecha_modificacion'] = ticket['fecha_creacion']
            
            self.tickets.append(ticket)
            self.save_tickets()
            self.refresh_ticket_list()
            self.update_status(f"Ticket {ticket['id']} creado")
    
    def edit_ticket(self):
        """Editar ticket seleccionado"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Selección", "Por favor seleccione un ticket para editar")
            return
        
        item = self.tree.item(selection[0])
        ticket_id = item['values'][0]
        
        # Buscar ticket
        ticket = next((t for t in self.tickets if t['id'] == ticket_id), None)
        if not ticket:
            messagebox.showerror("Error", "No se encontró el ticket")
            return
        
        dialog = TicketDialog(self.root, title="Editar Ticket", ticket=ticket)
        if dialog.result:
            # Actualizar ticket
            ticket.update(dialog.result)
            ticket['fecha_modificacion'] = datetime.now().strftime("%Y-%m-%d %H:%M")
            
            self.save_tickets()
            self.refresh_ticket_list()
            self.update_status(f"Ticket {ticket_id} actualizado")
    
    def delete_ticket(self):
        """Eliminar ticket seleccionado"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Selección", "Por favor seleccione un ticket para eliminar")
            return
        
        item = self.tree.item(selection[0])
        ticket_id = item['values'][0]
        
        if messagebox.askyesno("Confirmar", f"¿Está seguro de eliminar el ticket {ticket_id}?"):
            self.tickets = [t for t in self.tickets if t['id'] != ticket_id]
            self.save_tickets()
            self.refresh_ticket_list()
            self.update_status(f"Ticket {ticket_id} eliminado")
    
    def filter_tickets(self, *args):
        """Filtrar tickets según búsqueda y estado"""
        search_term = self.search_var.get().lower()
        status_filter = self.status_filter.get()
        
        # Limpiar lista
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Filtrar y mostrar tickets
        for ticket in self.tickets:
            # Filtro por texto
            if search_term:
                searchable_text = f"{ticket.get('cliente', '')} {ticket.get('problema', '')} {ticket.get('descripcion', '')} {ticket.get('tecnico', '')}".lower()
                if search_term not in searchable_text:
                    continue
            
            # Filtro por estado
            if status_filter != "Todos" and ticket.get('estado') != status_filter:
                continue
            
            # Insertar ticket
            self.tree.insert('', tk.END, values=(
                ticket['id'],
                ticket.get('cliente', ''),
                ticket.get('problema', '')[:40] + ('...' if len(ticket.get('problema', '')) > 40 else ''),
                ticket.get('estado', ''),
                ticket.get('prioridad', ''),
                ticket.get('fecha_creacion', '').split()[0],  # Solo fecha, sin hora
                ticket.get('tecnico', '')
            ))
    
    def refresh_ticket_list(self):
        """Refrescar la lista de tickets"""
        self.filter_tickets()
        self.update_status(f"Total de tickets: {len(self.tickets)}")
    
    def export_tickets(self):
        """Exportar tickets a archivo"""
        if not self.tickets:
            messagebox.showinfo("Exportar", "No hay tickets para exportar")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Exportar Tickets",
            defaultextension=".txt",
            filetypes=[("Archivo de texto", "*.txt"), ("JSON", "*.json"), ("Todos los archivos", "*.*")]
        )
        
        if file_path:
            try:
                if file_path.endswith('.json'):
                    with open(file_path, 'w', encoding='utf-8') as f:
                        json.dump(self.tickets, f, indent=2, ensure_ascii=False)
                else:
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write("REPORTE DE TICKETS - TICKET TRACKER\n")
                        f.write("=" * 50 + "\n\n")
                        
                        for ticket in self.tickets:
                            f.write(f"ID: {ticket['id']}\n")
                            f.write(f"Cliente: {ticket.get('cliente', 'N/A')}\n")
                            f.write(f"Problema: {ticket.get('problema', 'N/A')}\n")
                            f.write(f"Estado: {ticket.get('estado', 'N/A')}\n")
                            f.write(f"Prioridad: {ticket.get('prioridad', 'N/A')}\n")
                            f.write(f"Técnico: {ticket.get('tecnico', 'N/A')}\n")
                            f.write(f"Fecha: {ticket.get('fecha_creacion', 'N/A')}\n")
                            f.write(f"Descripción: {ticket.get('descripcion', 'N/A')}\n")
                            f.write(f"Solución: {ticket.get('solucion', 'N/A')}\n")
                            f.write("-" * 50 + "\n\n")
                
                messagebox.showinfo("Exportar", f"Tickets exportados a:\n{file_path}")
                self.update_status("Tickets exportados exitosamente")
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al exportar: {str(e)}")
    
    def load_tickets(self):
        """Cargar tickets desde archivo"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    self.tickets = json.load(f)
                self.refresh_ticket_list()
                self.update_status(f"Cargados {len(self.tickets)} tickets")
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar tickets: {str(e)}")
                self.tickets = []
        else:
            self.tickets = []
    
    def save_tickets(self):
        """Guardar tickets a archivo"""
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.tickets, f, indent=2, ensure_ascii=False)
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar tickets: {str(e)}")
    
    def update_status(self, message: str):
        """Actualizar barra de estado"""
        self.status_bar.config(text=message)
        self.root.after(3000, lambda: self.status_bar.config(text="Listo"))
    
    def run(self):
        """Ejecutar la aplicación"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
    
    def on_closing(self):
        """Manejar cierre de aplicación"""
        self.save_tickets()
        self.root.destroy()


class TicketDialog:
    def __init__(self, parent, title="Ticket", ticket=None):
        self.result = None
        self.dialog = tk.Toplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("500x600")
        self.dialog.resizable(False, False)
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Centrar diálogo
        self.dialog.update_idletasks()
        x = parent.winfo_x() + (parent.winfo_width() - 500) // 2
        y = parent.winfo_y() + (parent.winfo_height() - 600) // 2
        self.dialog.geometry(f"+{x}+{y}")
        
        self.create_widgets(ticket)
        
        # Focus en primer campo
        self.cliente_entry.focus()
        
        # Esperar resultado
        self.dialog.wait_window()
    
    def create_widgets(self, ticket=None):
        """Crear widgets del diálogo"""
        main_frame = ttk.Frame(self.dialog, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Cliente
        ttk.Label(main_frame, text="Cliente / Empresa:", font=('Segoe UI', 10, 'bold')).pack(anchor=tk.W, pady=(0, 5))
        self.cliente_var = tk.StringVar(value=ticket.get('cliente', '') if ticket else '')
        self.cliente_entry = ttk.Entry(main_frame, textvariable=self.cliente_var, width=60)
        self.cliente_entry.pack(fill=tk.X, pady=(0, 15))
        
        # Problema
        ttk.Label(main_frame, text="Problema (resumen):", font=('Segoe UI', 10, 'bold')).pack(anchor=tk.W, pady=(0, 5))
        self.problema_var = tk.StringVar(value=ticket.get('problema', '') if ticket else '')
        problema_entry = ttk.Entry(main_frame, textvariable=self.problema_var, width=60)
        problema_entry.pack(fill=tk.X, pady=(0, 15))
        
        # Descripción detallada
        ttk.Label(main_frame, text="Descripción detallada:", font=('Segoe UI', 10, 'bold')).pack(anchor=tk.W, pady=(0, 5))
        self.descripcion_text = tk.Text(main_frame, height=6, width=60, wrap=tk.WORD)
        self.descripcion_text.pack(fill=tk.X, pady=(0, 15))
        if ticket:
            self.descripcion_text.insert('1.0', ticket.get('descripcion', ''))
        
        # Frame para campos en dos columnas
        fields_frame = ttk.Frame(main_frame)
        fields_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Columna izquierda
        left_frame = ttk.Frame(fields_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        # Estado
        ttk.Label(left_frame, text="Estado:", font=('Segoe UI', 10, 'bold')).pack(anchor=tk.W, pady=(0, 5))
        self.estado_var = tk.StringVar(value=ticket.get('estado', 'Pendiente') if ticket else 'Pendiente')
        estado_combo = ttk.Combobox(left_frame, textvariable=self.estado_var, 
                                   values=["Pendiente", "En Progreso", "Completado"], state="readonly")
        estado_combo.pack(fill=tk.X, pady=(0, 10))
        
        # Prioridad
        ttk.Label(left_frame, text="Prioridad:", font=('Segoe UI', 10, 'bold')).pack(anchor=tk.W, pady=(0, 5))
        self.prioridad_var = tk.StringVar(value=ticket.get('prioridad', 'Media') if ticket else 'Media')
        prioridad_combo = ttk.Combobox(left_frame, textvariable=self.prioridad_var,
                                      values=["Baja", "Media", "Alta", "Crítica"], state="readonly")
        prioridad_combo.pack(fill=tk.X, pady=(0, 10))
        
        # Columna derecha
        right_frame = ttk.Frame(fields_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.X, expand=True)
        
        # Técnico
        ttk.Label(right_frame, text="Técnico asignado:", font=('Segoe UI', 10, 'bold')).pack(anchor=tk.W, pady=(0, 5))
        self.tecnico_var = tk.StringVar(value=ticket.get('tecnico', '') if ticket else '')
        tecnico_entry = ttk.Entry(right_frame, textvariable=self.tecnico_var)
        tecnico_entry.pack(fill=tk.X, pady=(0, 10))
        
        # Solución (solo si es edición)
        if ticket:
            ttk.Label(main_frame, text="Solución aplicada:", font=('Segoe UI', 10, 'bold')).pack(anchor=tk.W, pady=(0, 5))
            self.solucion_text = tk.Text(main_frame, height=4, width=60, wrap=tk.WORD)
            self.solucion_text.pack(fill=tk.X, pady=(0, 15))
            self.solucion_text.insert('1.0', ticket.get('solucion', ''))
        else:
            self.solucion_text = None
        
        # Botones
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=(20, 0))
        
        ttk.Button(button_frame, text="Cancelar", command=self.cancel).pack(side=tk.RIGHT, padx=(10, 0))
        ttk.Button(button_frame, text="Guardar", command=self.save).pack(side=tk.RIGHT)
        
        # Atajos de teclado
        self.dialog.bind('<Return>', lambda e: self.save())
        self.dialog.bind('<Escape>', lambda e: self.cancel())
    
    def save(self):
        """Guardar ticket"""
        # Validar campos obligatorios
        if not self.cliente_var.get().strip():
            messagebox.showwarning("Validación", "El campo Cliente es obligatorio")
            self.cliente_entry.focus()
            return
        
        if not self.problema_var.get().strip():
            messagebox.showwarning("Validación", "El campo Problema es obligatorio")
            return
        
        # Crear resultado
        self.result = {
            'cliente': self.cliente_var.get().strip(),
            'problema': self.problema_var.get().strip(),
            'descripcion': self.descripcion_text.get('1.0', tk.END).strip(),
            'estado': self.estado_var.get(),
            'prioridad': self.prioridad_var.get(),
            'tecnico': self.tecnico_var.get().strip()
        }
        
        if self.solucion_text:
            self.result['solucion'] = self.solucion_text.get('1.0', tk.END).strip()
        
        self.dialog.destroy()
    
    def cancel(self):
        """Cancelar diálogo"""
        self.dialog.destroy()


if __name__ == "__main__":
    app = TicketTracker()
    app.run()