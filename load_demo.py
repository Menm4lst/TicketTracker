#!/usr/bin/env python3
"""
Script para cargar tickets de demostración en la aplicación TicketTracker
"""

import json
import shutil
import os

def load_demo_tickets():
    """Cargar tickets de demostración"""
    try:
        # Hacer backup del archivo actual si existe
        if os.path.exists('tickets.json'):
            shutil.copy('tickets.json', 'tickets_backup.json')
            print("📁 Backup creado: tickets_backup.json")
        
        # Cargar tickets demo 
        with open('demo_tickets.json', 'r', encoding='utf-8') as f:
            demo_tickets = json.load(f)
        
        # Guardar como archivo principal
        with open('tickets.json', 'w', encoding='utf-8') as f:
            json.dump(demo_tickets, f, ensure_ascii=False, indent=2)
        
        print(f"✅ Se cargaron {len(demo_tickets)} tickets de demostración")
        print("\nTickets cargados:")
        for ticket in demo_tickets:
            status_icon = {
                'Pendiente': '⏳',
                'En Progreso': '🔄', 
                'Completado': '✅'
            }.get(ticket['estado'], '📋')
            
            priority_icon = {
                'Baja': '🟢',
                'Media': '🟡',
                'Alta': '🟠', 
                'Crítica': '🔴'
            }.get(ticket['prioridad'], '⚪')
            
            print(f"  {status_icon} {priority_icon} {ticket['id']} - {ticket['cliente']}")
            print(f"    Problema: {ticket['problema']}")
            print()
        
        print("🚀 Ahora puedes ejecutar la aplicación y probar el nuevo diálogo!")
        
    except Exception as e:
        print(f"❌ Error cargando tickets demo: {e}")

if __name__ == "__main__":
    load_demo_tickets()