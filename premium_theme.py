"""
Colores y estilos para que se vea bien
Tema oscuro con toques dorados
"""

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QLinearGradient, QColor

class PremiumDarkTheme:
    """Todo lo relacionado con colores y estilos"""
    
    # Los colores que usamos
    COLORS = {
        # Dorados
        'primary_gold': '#FFD700',           # El dorado principal
        'primary_gold_dark': '#B8860B',     # Dorado más oscuro
        'primary_gold_light': '#FFF8DC',    # Dorado clarito
        'accent_gold': '#DAA520',           # Dorado medio
        'warm_gold': '#FFDC73',             # Dorado cálido
        
        # Fondos oscuros
        'background_primary': '#1A1A1A',    # Negro suave principal
        'background_secondary': '#212121',   # Negro medio
        'background_tertiary': '#2C2C2C',   # Gris oscuro
        'surface_elevated': '#303030',      # Superficie elevada
        'surface_card': '#252525',          # Tarjetas
        
        # Textos
        'text_primary': '#FFFFFF',          # Blanco puro
        'text_secondary': '#E0E0E0',        # Gris claro
        'text_tertiary': '#BDBDBD',         # Gris medio
        'text_disabled': '#757575',         # Gris oscuro
        
        # Estados
        'success': '#4CAF50',               # Verde éxito
        'warning': '#FF9800',               # Naranja advertencia
        'error': '#F44336',                 # Rojo error
        'info': '#2196F3',                  # Azul información
        
        # Bordes y divisores
        'border_primary': '#404040',        # Borde principal
        'border_secondary': '#505050',      # Borde secundario
        'border_gold': '#DAA520',          # Borde dorado
        'divider': '#3A3A3A',              # Divisor
        
        # Overlays y sombras
        'overlay_light': 'rgba(255, 215, 0, 0.1)',    # Overlay dorado claro
        'overlay_medium': 'rgba(255, 215, 0, 0.2)',   # Overlay dorado medio
        'shadow_dark': 'rgba(0, 0, 0, 0.6)',          # Sombra oscura
        'shadow_gold': 'rgba(255, 215, 0, 0.3)',      # Sombra dorada
    }
    
    @staticmethod
    def get_premium_style():
        """Los estilos CSS para que todo se vea bonito"""
        colors = PremiumDarkTheme.COLORS
        
        return f"""
        /* Configuración base */
        QMainWindow, QDialog, QWidget {{
            background-color: {colors['background_primary']};
            color: {colors['text_primary']};
            font-family: 'Segoe UI', 'Roboto', sans-serif;
            font-size: 14px;
        }}
        
        /* === BOTONES PREMIUM === */
        QPushButton.primary {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {colors['primary_gold']}, 
                stop:1 {colors['primary_gold_dark']});
            border: none;
            border-radius: 8px;
            color: {colors['background_primary']};
            font-weight: 700;
            font-size: 14px;
            padding: 12px 24px;
            min-height: 40px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}
        
        QPushButton.primary:hover {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {colors['warm_gold']}, 
                stop:1 {colors['accent_gold']});
        }}
        
        QPushButton.primary:pressed {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {colors['primary_gold_dark']}, 
                stop:1 #996515);
        }}
        
        QPushButton.secondary {{
            background-color: {colors['surface_elevated']};
            border: 2px solid {colors['border_gold']};
            border-radius: 8px;
            color: {colors['text_primary']};
            font-weight: 600;
            font-size: 14px;
            padding: 10px 20px;
            min-height: 40px;
        }}
        
        QPushButton.secondary:hover {{
            background-color: {colors['background_tertiary']};
            border-color: {colors['primary_gold']};
            color: {colors['primary_gold']};
        }}
        
        QPushButton.danger {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {colors['error']}, 
                stop:1 #D32F2F);
            border: none;
            border-radius: 8px;
            color: white;
            font-weight: 600;
            font-size: 14px;
            padding: 10px 20px;
            min-height: 40px;
        }}
        
        QPushButton.danger:hover {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #FF5252, 
                stop:1 {colors['error']});
        }}
        
        /* === CAMPOS DE ENTRADA PREMIUM === */
        QLineEdit, QTextEdit {{
            background-color: {colors['surface_card']};
            border: 2px solid {colors['border_primary']};
            border-radius: 8px;
            padding: 12px 16px;
            font-size: 14px;
            color: {colors['text_primary']};
            selection-background-color: {colors['primary_gold']};
            selection-color: {colors['background_primary']};
        }}
        
        QLineEdit:focus, QTextEdit:focus {{
            border-color: {colors['primary_gold']};
            background-color: {colors['background_secondary']};
        }}
        
        QLineEdit:hover, QTextEdit:hover {{
            border-color: {colors['border_secondary']};
            background-color: {colors['background_secondary']};
        }}
        
        /* === COMBOBOX PREMIUM === */
        QComboBox {{
            background-color: {colors['surface_card']};
            border: 2px solid {colors['border_primary']};
            border-radius: 8px;
            padding: 10px 16px;
            font-size: 14px;
            color: {colors['text_primary']};
            min-height: 24px;
        }}
        
        QComboBox:focus {{
            border-color: {colors['primary_gold']};
        }}
        
        QComboBox:hover {{
            border-color: {colors['border_secondary']};
            background-color: {colors['background_secondary']};
        }}
        
        QComboBox::drop-down {{
            subcontrol-origin: padding;
            subcontrol-position: top right;
            width: 30px;
            border: none;
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 transparent, 
                stop:0.7 transparent, 
                stop:1 {colors['primary_gold']});
            border-top-right-radius: 6px;
            border-bottom-right-radius: 6px;
        }}
        
        QComboBox::down-arrow {{
            image: none;
            border: none;
            width: 0;
            height: 0;
            border-left: 6px solid transparent;
            border-right: 6px solid transparent;
            border-top: 8px solid {colors['background_primary']};
        }}
        
        QComboBox QAbstractItemView {{
            background-color: {colors['surface_elevated']};
            border: 2px solid {colors['border_gold']};
            border-radius: 8px;
            color: {colors['text_primary']};
            selection-background-color: {colors['primary_gold']};
            selection-color: {colors['background_primary']};
            padding: 4px;
        }}
        
        /* === TABLA PREMIUM === */
        QTableWidget {{
            background-color: {colors['surface_card']};
            alternate-background-color: {colors['background_secondary']};
            border: 2px solid {colors['border_primary']};
            border-radius: 12px;
            gridline-color: {colors['divider']};
            font-size: 14px;
            color: {colors['text_primary']};
        }}
        
        QTableWidget::item {{
            padding: 12px 8px;
            border: none;
            border-bottom: 1px solid {colors['divider']};
        }}
        
        QTableWidget::item:selected {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {colors['primary_gold']}, 
                stop:1 {colors['accent_gold']});
            color: {colors['background_primary']};
            font-weight: 600;
        }}
        
        QTableWidget::item:hover {{
            background-color: {colors['surface_elevated']};
            border-left: 4px solid {colors['primary_gold']};
        }}
        
        QHeaderView::section {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {colors['background_tertiary']}, 
                stop:1 {colors['background_secondary']});
            border: none;
            border-bottom: 3px solid {colors['primary_gold']};
            border-right: 1px solid {colors['divider']};
            padding: 16px 12px;
            font-weight: 700;
            font-size: 14px;
            color: {colors['primary_gold']};
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}
        
        QHeaderView::section:hover {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {colors['surface_elevated']}, 
                stop:1 {colors['background_tertiary']});
        }}
        
        /* === LABELS PREMIUM === */
        QLabel.title {{
            font-size: 28px;
            font-weight: 800;
            color: {colors['primary_gold']};
            margin: 0px 0px 8px 0px;
        }}
        
        QLabel.subtitle {{
            font-size: 16px;
            font-weight: 400;
            color: {colors['text_secondary']};
            margin: 0px 0px 20px 0px;
        }}
        
        QLabel.section {{
            font-size: 16px;
            font-weight: 700;
            color: {colors['primary_gold']};
            margin: 20px 0px 12px 0px;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        
        /* === GROUPBOX PREMIUM === */
        QGroupBox {{
            font-weight: 700;
            font-size: 16px;
            color: {colors['primary_gold']};
            border: 2px solid {colors['border_gold']};
            border-radius: 12px;
            margin: 20px 0px;
            padding-top: 20px;
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {colors['surface_card']}, 
                stop:1 {colors['background_secondary']});
        }}
        
        QGroupBox::title {{
            subcontrol-origin: margin;
            left: 20px;
            padding: 4px 12px;
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {colors['primary_gold']}, 
                stop:1 {colors['accent_gold']});
            color: {colors['background_primary']};
            border-radius: 6px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}
        
        /* === FRAMES Y CONTENEDORES === */
        QFrame {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {colors['surface_card']}, 
                stop:1 {colors['background_secondary']});
            border: 1px solid {colors['border_primary']};
            border-radius: 12px;
        }}
        
        QFrame[frameShape="4"] {{ /* StyledPanel */
            border: 2px solid {colors['border_gold']};
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {colors['surface_elevated']}, 
                stop:1 {colors['surface_card']});
        }}
        
        QFrame[frameShape="5"] {{ /* VLine separator */
            background-color: {colors['primary_gold']};
            max-width: 2px;
            margin: 8px 12px;
        }}
        
        /* === BARRA DE ESTADO PREMIUM === */
        QStatusBar {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {colors['background_secondary']}, 
                stop:1 {colors['background_primary']});
            border-top: 2px solid {colors['primary_gold']};
            color: {colors['text_secondary']};
            font-size: 12px;
            font-weight: 500;
            padding: 8px;
        }}
        
        /* === SCROLLBARS PREMIUM === */
        QScrollBar:vertical {{
            background-color: {colors['background_secondary']};
            width: 14px;
            border-radius: 7px;
            margin: 2px;
        }}
        
        QScrollBar::handle:vertical {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {colors['primary_gold']}, 
                stop:1 {colors['accent_gold']});
            border-radius: 6px;
            min-height: 30px;
            margin: 2px;
        }}
        
        QScrollBar::handle:vertical:hover {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {colors['warm_gold']}, 
                stop:1 {colors['primary_gold']});
        }}
        
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
        
        QScrollBar:horizontal {{
            background-color: {colors['background_secondary']};
            height: 14px;
            border-radius: 7px;
            margin: 2px;
        }}
        
        QScrollBar::handle:horizontal {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {colors['primary_gold']}, 
                stop:1 {colors['accent_gold']});
            border-radius: 6px;
            min-width: 30px;
            margin: 2px;
        }}
        
        /* === CHECKBOX PREMIUM === */
        QCheckBox {{
            color: {colors['text_primary']};
            font-size: 14px;
            font-weight: 500;
            spacing: 8px;
        }}
        
        QCheckBox::indicator {{
            width: 20px;
            height: 20px;
            border: 2px solid {colors['border_primary']};
            border-radius: 4px;
            background-color: {colors['surface_card']};
        }}
        
        QCheckBox::indicator:hover {{
            border-color: {colors['primary_gold']};
        }}
        
        QCheckBox::indicator:checked {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 {colors['primary_gold']}, 
                stop:1 {colors['accent_gold']});
            border-color: {colors['primary_gold']};
        }}
        
        QCheckBox::indicator:checked:hover {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 {colors['warm_gold']}, 
                stop:1 {colors['primary_gold']});
        }}
        
        /* === SPINBOX PREMIUM === */
        QSpinBox {{
            background-color: {colors['surface_card']};
            border: 2px solid {colors['border_primary']};
            border-radius: 8px;
            padding: 8px 12px;
            font-size: 14px;
            color: {colors['text_primary']};
            min-height: 24px;
        }}
        
        QSpinBox:focus {{
            border-color: {colors['primary_gold']};
        }}
        
        QSpinBox::up-button, QSpinBox::down-button {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {colors['primary_gold']}, 
                stop:1 {colors['accent_gold']});
            border: none;
            width: 24px;
            border-radius: 4px;
            margin: 2px;
        }}
        
        QSpinBox::up-button:hover, QSpinBox::down-button:hover {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {colors['warm_gold']}, 
                stop:1 {colors['primary_gold']});
        }}
        
        /* === TOOLTIPS PREMIUM === */
        QToolTip {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {colors['background_primary']}, 
                stop:1 {colors['background_secondary']});
            color: {colors['primary_gold']};
            border: 2px solid {colors['primary_gold']};
            border-radius: 8px;
            padding: 8px 12px;
            font-size: 12px;
            font-weight: 500;
        }}
        
        /* === EFECTOS ESPECIALES === */
        QPushButton:focus {{
            outline: 2px solid {colors['primary_gold']};
            outline-offset: 2px;
        }}
        
        QWidget:focus {{
            outline: none;
        }}
        
        /* === ESTADOS DE PRIORIDAD === */
        QTableWidget::item[priority="Crítica"] {{
            border-left: 4px solid {colors['error']};
            background-color: rgba(244, 67, 54, 0.1);
        }}
        
        QTableWidget::item[priority="Alta"] {{
            border-left: 4px solid {colors['warning']};
            background-color: rgba(255, 152, 0, 0.1);
        }}
        
        QTableWidget::item[priority="Media"] {{
            border-left: 4px solid {colors['primary_gold']};
            background-color: {colors['overlay_light']};
        }}
        
        QTableWidget::item[priority="Baja"] {{
            border-left: 4px solid {colors['info']};
            background-color: rgba(33, 150, 243, 0.1);
        }}
        """

class GoldAccentAnimations:
    """Animaciones y efectos especiales con acentos dorados"""
    
    @staticmethod
    def apply_glow_effect(widget, color='#FFD700'):
        """Aplicar efecto de brillo dorado"""
        effect_style = f"""
        {widget.objectName()} {{
            border: 2px solid {color};
            border-radius: 8px;
            background-color: rgba(255, 215, 0, 0.1);
            box-shadow: 0px 0px 20px rgba(255, 215, 0, 0.3);
        }}
        """
        return effect_style
    
    @staticmethod
    def get_gradient_button_style(start_color='#FFD700', end_color='#B8860B'):
        """Crear estilo de botón con gradiente personalizado"""
        return f"""
        QPushButton {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {start_color}, 
                stop:1 {end_color});
            border: none;
            border-radius: 8px;
            color: #1A1A1A;
            font-weight: 700;
            padding: 12px 24px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}
        
        QPushButton:hover {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #FFDC73, 
                stop:1 {start_color});
            box-shadow: 0px 4px 15px rgba(255, 215, 0, 0.4);
        }}
        
        QPushButton:pressed {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {end_color}, 
                stop:1 #996515);
            transform: translateY(2px);
        }}
        """

class PremiumIcons:
    """Iconos premium para la interfaz"""
    
    # Iconos con estilo premium
    ICONS = {
        'new_ticket': '✨',
        'edit': '✏️',
        'delete': '🗑️',
        'export': '📄',
        'config': '⚙️',
        'search': '🔍',
        'filter': '📊',
        'priority': '⚡',
        'client': '👤',
        'problem': '🔧',
        'status': '📊',
        'technician': '👨‍💻',
        'date': '📅',
        'save': '💾',
        'cancel': '❌',
        'success': '✅',
        'warning': '⚠️',
        'error': '🚨',
        'info': 'ℹ️',
        'stats': '📈',
        'backup': '💾',
        'theme': '🎨',
        'company': '🏢'
    }
    
    @staticmethod
    def get_icon(name):
        """Obtener icono por nombre"""
        return PremiumIcons.ICONS.get(name, '●')