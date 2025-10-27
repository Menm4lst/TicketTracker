#!/usr/bin/env python3
"""
Tests básicos para TicketTracker
"""

import unittest
import tempfile
import os
import json
import sys

# Agregar el directorio padre al path para importar módulos
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import TicketValidator, Config, DataExporter

class TestTicketValidator(unittest.TestCase):
    """Tests para el validador de tickets"""
    
    def test_valid_ticket(self):
        """Test con ticket válido"""
        ticket = {
            'cliente': 'Empresa ABC',
            'problema': 'No funciona la impresora',
            'descripcion': 'La impresora no responde',
            'estado': 'Pendiente',
            'prioridad': 'Media',
            'tecnico': 'Juan Pérez'
        }
        
        is_valid, message = TicketValidator.validate_ticket(ticket)
        self.assertTrue(is_valid)
        self.assertEqual(message, "")
    
    def test_missing_required_fields(self):
        """Test con campos obligatorios faltantes"""
        # Sin cliente
        ticket = {
            'problema': 'Problema de red'
        }
        is_valid, message = TicketValidator.validate_ticket(ticket)
        self.assertFalse(is_valid)
        self.assertIn("cliente", message.lower())
        
        # Sin problema
        ticket = {
            'cliente': 'Empresa XYZ'
        }
        is_valid, message = TicketValidator.validate_ticket(ticket)
        self.assertFalse(is_valid)
        self.assertIn("problema", message.lower())
    
    def test_invalid_state(self):
        """Test con estado inválido"""
        ticket = {
            'cliente': 'Empresa ABC',
            'problema': 'Error de sistema',
            'estado': 'Estado Inválido'
        }
        
        is_valid, message = TicketValidator.validate_ticket(ticket)
        self.assertFalse(is_valid)
        self.assertIn("Estado inválido", message)
    
    def test_invalid_priority(self):
        """Test con prioridad inválida"""
        ticket = {
            'cliente': 'Empresa ABC',
            'problema': 'Error de sistema',
            'prioridad': 'Prioridad Inválida'
        }
        
        is_valid, message = TicketValidator.validate_ticket(ticket)
        self.assertFalse(is_valid)
        self.assertIn("Prioridad inválida", message)
    
    def test_field_length_validation(self):
        """Test de validación de longitud de campos"""
        ticket = {
            'cliente': 'A' * 201,  # Muy largo
            'problema': 'Problema simple'
        }
        
        is_valid, message = TicketValidator.validate_ticket(ticket)
        self.assertFalse(is_valid)
        self.assertIn("demasiado largo", message)

class TestConfig(unittest.TestCase):
    """Tests para la configuración"""
    
    def test_default_config(self):
        """Test de configuración por defecto"""
        config = Config.DEFAULT_CONFIG
        
        self.assertIn('window_geometry', config)
        self.assertIn('theme', config)
        self.assertIn('auto_backup', config)
        self.assertEqual(config['theme'], 'light')
        self.assertTrue(config['auto_backup'])
    
    def test_valid_states_and_priorities(self):
        """Test de estados y prioridades válidas"""
        self.assertIn('Pendiente', Config.VALID_STATES)
        self.assertIn('En Progreso', Config.VALID_STATES)
        self.assertIn('Completado', Config.VALID_STATES)
        
        self.assertIn('Baja', Config.VALID_PRIORITIES)
        self.assertIn('Media', Config.VALID_PRIORITIES)
        self.assertIn('Alta', Config.VALID_PRIORITIES)
        self.assertIn('Crítica', Config.VALID_PRIORITIES)

class TestDataExporter(unittest.TestCase):
    """Tests para el exportador de datos"""
    
    def setUp(self):
        """Configurar datos de prueba"""
        self.test_tickets = [
            {
                'id': 'TEST001',
                'cliente': 'Empresa Test',
                'problema': 'Problema de prueba',
                'descripcion': 'Descripción detallada',
                'estado': 'Completado',
                'prioridad': 'Media',
                'tecnico': 'Técnico Test',
                'fecha_creacion': '2024-01-01 10:00:00',
                'fecha_modificacion': '2024-01-01 11:00:00',
                'solucion': 'Solución aplicada'
            }
        ]
    
    def test_export_to_txt(self):
        """Test de exportación a TXT"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            temp_file = f.name
        
        try:
            success = DataExporter.export_to_txt(self.test_tickets, temp_file, "Empresa Test")
            self.assertTrue(success)
            
            # Verificar que el archivo se creó y tiene contenido
            self.assertTrue(os.path.exists(temp_file))
            
            with open(temp_file, 'r', encoding='utf-8') as f:
                content = f.read()
                self.assertIn('TICKET TRACKER', content)
                self.assertIn('Empresa Test', content)
                self.assertIn('TEST001', content)
                self.assertIn('Problema de prueba', content)
                
        finally:
            # Limpiar archivo temporal
            if os.path.exists(temp_file):
                os.unlink(temp_file)
    
    def test_export_to_csv(self):
        """Test de exportación a CSV"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            temp_file = f.name
        
        try:
            success = DataExporter.export_to_csv(self.test_tickets, temp_file)
            self.assertTrue(success)
            
            # Verificar que el archivo se creó y tiene contenido
            self.assertTrue(os.path.exists(temp_file))
            
            with open(temp_file, 'r', encoding='utf-8') as f:
                content = f.read()
                self.assertIn('ID,Cliente,Problema', content)  # Headers
                self.assertIn('TEST001', content)
                self.assertIn('Empresa Test', content)
                
        finally:
            # Limpiar archivo temporal
            if os.path.exists(temp_file):
                os.unlink(temp_file)

def run_tests():
    """Ejecutar todos los tests"""
    print("🧪 Ejecutando tests de TicketTracker...")
    print("=" * 50)
    
    # Crear suite de tests
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Agregar tests
    suite.addTests(loader.loadTestsFromTestCase(TestTicketValidator))
    suite.addTests(loader.loadTestsFromTestCase(TestConfig))
    suite.addTests(loader.loadTestsFromTestCase(TestDataExporter))
    
    # Ejecutar tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Mostrar resumen
    print("\n" + "=" * 50)
    if result.wasSuccessful():
        print("✅ Todos los tests pasaron exitosamente!")
    else:
        print(f"❌ {len(result.failures)} tests fallaron")
        print(f"⚠️ {len(result.errors)} errores encontrados")
    
    print(f"📊 Tests ejecutados: {result.testsRun}")
    print("=" * 50)
    
    return result.wasSuccessful()

if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)