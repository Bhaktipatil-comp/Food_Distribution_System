"""
Premium UI Styling System with Glassmorphism & Modern Design
"""

COLORS = {
    # Primary gradient colors
    'primary': '#10b981',
    'primary_light': '#34d399',
    'primary_dark': '#059669',
    'primary_gradient': 'qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #10b981, stop:1 #059669)',
    
    # Secondary gradient colors
    'secondary': '#3b82f6',
    'secondary_light': '#60a5fa',
    'secondary_dark': '#2563eb',
    'secondary_gradient': 'qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #3b82f6, stop:1 #2563eb)',
    
    # Accent colors
    'accent': '#f59e0b',
    'accent_light': '#fbbf24',
    'accent_dark': '#d97706',
    'accent_gradient': 'qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #f59e0b, stop:1 #d97706)',
    
    # Status colors
    'success': '#10b981',
    'success_gradient': 'qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #10b981, stop:1 #059669)',
    'danger': '#ef4444',
    'danger_gradient': 'qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #ef4444, stop:1 #dc2626)',
    'warning': '#f59e0b',
    'info': '#3b82f6',
    
    # Purple theme
    'purple': '#8b5cf6',
    'purple_light': '#a78bfa',
    'purple_dark': '#7c3aed',
    'purple_gradient': 'qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #8b5cf6, stop:1 #7c3aed)',
    
    # Cyan theme
    'cyan': '#06b6d4',
    'cyan_light': '#22d3ee',
    'cyan_dark': '#0891b2',
    'cyan_gradient': 'qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #06b6d4, stop:1 #0891b2)',
    
    # Pink theme
    'pink': '#ec4899',
    'pink_gradient': 'qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #ec4899, stop:1 #db2777)',
    
    # Neutrals
    'text_dark': '#1f2937',
    'text_medium': '#4b5563',
    'text_light': '#6b7280',
    'text_muted': '#9ca3af',
    'bg_dark': '#111827',
    'bg_medium': '#1f2937',
    'bg_light': '#f3f4f6',
    'bg_lighter': '#f9fafb',
    'bg_white': '#ffffff',
    'border': '#e5e7eb',
    'border_light': '#f3f4f6',
    'hover': '#f9fafb',
    'overlay': 'rgba(255, 255, 255, 0.95)',
    'glass_bg': 'rgba(255, 255, 255, 0.85)',
    'glass_border': 'rgba(255, 255, 255, 0.3)',
}

def get_glass_button_style(color='primary'):
    """Generate glassmorphic button with gradient and shadow"""
    bg = COLORS.get(f'{color}_gradient', COLORS['primary_gradient'])
    
    return f"""
        QPushButton {{
            background: {bg};
            color: white;
            padding: 12px 28px;
            font-size: 14px;
            font-weight: 600;
            border: none;
            border-radius: 12px;
            letter-spacing: 0.3px;
        }}
        QPushButton:hover {{
            padding: 12px 28px;
            transform: translateY(-2px);
            box-shadow: 0 8px 16px rgba(0, 0, 0, 0.15);
        }}
        QPushButton:pressed {{
            padding: 12px 28px;
            transform: translateY(0px);
        }}
        QPushButton:disabled {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #d1d5db, stop:1 #9ca3af);
            color: #6b7280;
        }}
    """

BUTTON_PRIMARY = get_glass_button_style('primary')
BUTTON_SECONDARY = get_glass_button_style('secondary')
BUTTON_DANGER = get_glass_button_style('danger')
BUTTON_ACCENT = get_glass_button_style('accent')
BUTTON_PURPLE = get_glass_button_style('purple')
BUTTON_CYAN = get_glass_button_style('cyan')
BUTTON_SUCCESS = get_glass_button_style('success')

BUTTON_OUTLINE = f"""
    QPushButton {{
        background: transparent;
        color: {COLORS['primary']};
        padding: 10px 24px;
        font-size: 13px;
        font-weight: 600;
        border: 2px solid {COLORS['primary']};
        border-radius: 10px;
    }}
    QPushButton:hover {{
        background: {COLORS['primary']};
        color: white;
        border-color: {COLORS['primary']};
    }}
"""

BUTTON_SMALL = f"""
    QPushButton {{
        background: {COLORS['secondary_gradient']};
        color: white;
        padding: 8px 16px;
        font-size: 12px;
        font-weight: 600;
        border: none;
        border-radius: 8px;
        letter-spacing: 0.2px;
    }}
    QPushButton:hover {{
        padding: 8px 16px;
    }}
"""

# Icon button
BUTTON_ICON = f"""
    QPushButton {{
        background: {COLORS['glass_bg']};
        border: 1px solid {COLORS['border_light']};
        border-radius: 10px;
        padding: 10px;
        font-size: 16px;
    }}
    QPushButton:hover {{
        background: white;
        border-color: {COLORS['primary']};
    }}
"""

INPUT_STYLE = f"""
    QLineEdit, QSpinBox, QDoubleSpinBox, QTimeEdit {{
        padding: 12px 16px;
        border: 2px solid {COLORS['border']};
        border-radius: 10px;
        font-size: 14px;
        background-color: white;
        color: {COLORS['text_dark']};
        selection-background-color: {COLORS['primary_light']};
    }}
    QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QTimeEdit:focus {{
        border-color: {COLORS['primary']};
        background-color: {COLORS['bg_lighter']};
    }}
    QLineEdit:disabled, QSpinBox:disabled {{
        background-color: {COLORS['bg_light']};
        color: {COLORS['text_muted']};
        border-color: {COLORS['border_light']};
    }}
    QSpinBox::up-button, QSpinBox::down-button,
    QDoubleSpinBox::up-button, QDoubleSpinBox::down-button {{
        border: none;
        background: transparent;
        width: 20px;
    }}
    QSpinBox::up-button:hover, QDoubleSpinBox::up-button:hover {{
        background: {COLORS['hover']};
    }}
"""

SEARCH_INPUT_STYLE = f"""
    QLineEdit {{
        padding: 14px 20px 14px 45px;
        border: 2px solid {COLORS['border']};
        border-radius: 12px;
        font-size: 14px;
        background-color: {COLORS['bg_lighter']};
        color: {COLORS['text_dark']};
    }}
    QLineEdit:focus {{
        border-color: {COLORS['primary']};
        background-color: white;
    }}
"""

COMBO_STYLE = f"""
    QComboBox {{
        padding: 12px 16px;
        border: 2px solid {COLORS['border']};
        border-radius: 10px;
        font-size: 14px;
        background-color: white;
        color: {COLORS['text_dark']};
    }}
    QComboBox:focus {{
        border-color: {COLORS['primary']};
        background-color: {COLORS['bg_lighter']};
    }}
    QComboBox:hover {{
        border-color: {COLORS['primary_light']};
    }}
    QComboBox::drop-down {{
        border: none;
        padding-right: 15px;
    }}
    QComboBox::down-arrow {{
        width: 14px;
        height: 14px;
    }}
    QComboBox QAbstractItemView {{
        border: 2px solid {COLORS['border']};
        border-radius: 10px;
        background-color: white;
        selection-background-color: {COLORS['primary_light']};
        selection-color: white;
        padding: 5px;
    }}
    QComboBox QAbstractItemView::item {{
        padding: 8px 12px;
        border-radius: 6px;
    }}
"""

TABLE_STYLE = f"""
    QTableWidget {{
        border: none;
        gridline-color: {COLORS['border_light']};
        background-color: transparent;
        selection-background-color: {COLORS['primary_light']};
        selection-color: white;
        border-radius: 10px;
    }}
    QTableWidget::item {{
        padding: 14px 12px;
        border: none;
        color: {COLORS['text_dark']};
    }}
    QTableWidget::item:selected {{
        background-color: {COLORS['primary']};
        color: white;
        border-radius: 6px;
    }}
    QTableWidget::item:hover {{
        background-color: {COLORS['hover']};
    }}
    QHeaderView::section {{
        background-color: {COLORS['bg_lighter']};
        padding: 14px 12px;
        border: none;
        border-bottom: 2px solid {COLORS['border']};
        font-weight: 600;
        font-size: 13px;
        color: {COLORS['text_medium']};
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    QHeaderView::section:hover {{
        background-color: {COLORS['border_light']};
    }}
    QTableWidget::item:alternate {{
        background-color: {COLORS['bg_lighter']};
    }}
"""

CARD_GLASS = f"""
    QFrame {{
        background: {COLORS['glass_bg']};
        border: 1px solid {COLORS['glass_border']};
        border-radius: 16px;
        padding: 24px;
    }}
"""

CARD_ELEVATED = f"""
    QFrame {{
        background-color: white;
        border: none;
        border-radius: 16px;
        padding: 24px;
    }}
"""

CARD_GRADIENT = f"""
    QFrame {{
        background: {COLORS['primary_gradient']};
        border: none;
        border-radius: 16px;
        padding: 24px;
    }}
"""

TAB_STYLE = f"""
    QTabWidget::pane {{
        border: none;
        background-color: white;
        border-radius: 16px;
        padding: 5px;
    }}
    QTabBar::tab {{
        background-color: transparent;
        color: {COLORS['text_medium']};
        padding: 14px 28px;
        margin-right: 8px;
        border-radius: 12px;
        font-weight: 600;
        font-size: 13px;
        letter-spacing: 0.3px;
    }}
    QTabBar::tab:selected {{
        background: {COLORS['primary_gradient']};
        color: white;
    }}
    QTabBar::tab:hover {{
        background-color: {COLORS['hover']};
    }}
    QTabBar::tab:selected:hover {{
        background: {COLORS['primary_gradient']};
    }}
"""

TITLE_STYLE = f"""
    QLabel {{
        font-size: 24px;
        font-weight: 700;
        color: {COLORS['text_dark']};
        letter-spacing: -0.5px;
    }}
"""

SUBTITLE_STYLE = f"""
    QLabel {{
        font-size: 15px;
        font-weight: 500;
        color: {COLORS['text_light']};
        letter-spacing: 0.1px;
    }}
"""

MUTED_STYLE = f"""
    QLabel {{
        font-size: 13px;
        color: {COLORS['text_muted']};
    }}
"""

GROUPBOX_STYLE = f"""
    QGroupBox {{
        border: 2px solid {COLORS['border']};
        border-radius: 12px;
        margin-top: 12px;
        padding: 20px;
        font-weight: 600;
        font-size: 14px;
        background-color: white;
    }}
    QGroupBox::title {{
        subcontrol-origin: margin;
        subcontrol-position: top left;
        padding: 0 10px;
        color: {COLORS['primary']};
        background-color: white;
    }}
"""

SCROLLBAR_STYLE = f"""
    QScrollBar:vertical {{
        border: none;
        background: {COLORS['bg_lighter']};
        width: 12px;
        margin: 0;
        border-radius: 6px;
    }}
    QScrollBar::handle:vertical {{
        background: {COLORS['text_muted']};
        min-height: 30px;
        border-radius: 6px;
        margin: 2px;
    }}
    QScrollBar::handle:vertical:hover {{
        background: {COLORS['text_light']};
    }}
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
        height: 0px;
    }}
    QScrollBar:horizontal {{
        border: none;
        background: {COLORS['bg_lighter']};
        height: 12px;
        margin: 0;
        border-radius: 6px;
    }}
    QScrollBar::handle:horizontal {{
        background: {COLORS['text_muted']};
        min-width: 30px;
        border-radius: 6px;
        margin: 2px;
    }}
"""

GLOBAL_STYLE = f"""
    QWidget {{
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
        font-size: 14px;
        color: {COLORS['text_dark']};
    }}
    QMainWindow {{
        background-color: {COLORS['bg_light']};
    }}
    QMessageBox {{
        background-color: white;
    }}
    QMessageBox QLabel {{
        color: {COLORS['text_dark']};
        font-size: 14px;
    }}
    QMessageBox QPushButton {{
        min-width: 80px;
        padding: 8px 16px;
    }}
    {TABLE_STYLE}
    {INPUT_STYLE}
    {COMBO_STYLE}
    {SCROLLBAR_STYLE}
"""

def get_status_badge_style(status: str) -> str:
    """Get styled badge for status"""
    styles = {
        'active': f"""
            QLabel {{
                background: {COLORS['success_gradient']};
                color: white;
                padding: 6px 14px;
                border-radius: 12px;
                font-weight: 600;
                font-size: 11px;
                text-transform: uppercase;
                letter-spacing: 0.5px;
            }}
        """,
        'inactive': f"""
            QLabel {{
                background-color: {COLORS['text_muted']};
                color: white;
                padding: 6px 14px;
                border-radius: 12px;
                font-weight: 600;
                font-size: 11px;
                text-transform: uppercase;
                letter-spacing: 0.5px;
            }}
        """,
        'claimed': f"""
            QLabel {{
                background: {COLORS['info']};
                color: white;
                padding: 6px 14px;
                border-radius: 12px;
                font-weight: 600;
                font-size: 11px;
                text-transform: uppercase;
                letter-spacing: 0.5px;
            }}
        """
    }
    return styles.get(status.lower(), styles['inactive'])

def get_status_color(status: str) -> str:
    """Get color for status indicators"""
    colors = {
        'active': COLORS['success'],
        'inactive': COLORS['text_muted'],
        'claimed': COLORS['info'],
        'expired': COLORS['danger'],
        'pending': COLORS['warning']
    }
    return colors.get(status.lower(), COLORS['text_dark'])

def create_shadow_effect(blur=20, offset_y=4, opacity=0.15):
    """Create modern drop shadow effect"""
    from PyQt5.QtWidgets import QGraphicsDropShadowEffect
    from PyQt5.QtGui import QColor
    
    shadow = QGraphicsDropShadowEffect()
    shadow.setBlurRadius(blur)
    shadow.setXOffset(0)
    shadow.setYOffset(offset_y)
    shadow.setColor(QColor(0, 0, 0, int(opacity * 255)))
    return shadow

def create_glow_effect(color_hex, blur=15):
    """Create colored glow effect"""
    from PyQt5.QtWidgets import QGraphicsDropShadowEffect
    from PyQt5.QtGui import QColor
    
    glow = QGraphicsDropShadowEffect()
    glow.setBlurRadius(blur)
    glow.setXOffset(0)
    glow.setYOffset(0)
    glow.setColor(QColor(color_hex))
    return glow

def create_fade_animation(widget, duration=300, start_value=0, end_value=1):
    """Create fade in/out animation"""
    from PyQt5.QtCore import QPropertyAnimation, QEasingCurve
    
    animation = QPropertyAnimation(widget, b"windowOpacity")
    animation.setDuration(duration)
    animation.setStartValue(start_value)
    animation.setEndValue(end_value)
    animation.setEasingCurve(QEasingCurve.Type.InOutQuad)
    return animation

def create_slide_animation(widget, duration=300, start_pos=None, end_pos=None):
    """Create slide animation"""
    from PyQt5.QtCore import QPropertyAnimation, QEasingCurve
    
    animation = QPropertyAnimation(widget, b"pos")
    animation.setDuration(duration)
    if start_pos:
        animation.setStartValue(start_pos)
    if end_pos:
        animation.setEndValue(end_pos)
    animation.setEasingCurve(QEasingCurve.Type.OutCubic)
    return animation

STAT_CARD_STYLE = f"""
    QFrame {{
        background: {COLORS['primary_gradient']};
        border: none;
        border-radius: 14px;
        padding: 20px;
        min-width: 140px;
    }}
"""

def get_stat_card_gradient(color='primary'):
    """Get gradient for stat cards"""
    return f"""
        QFrame {{
            background: {COLORS.get(f'{color}_gradient', COLORS['primary_gradient'])};
            border: none;
            border-radius: 14px;
            padding: 20px;
            min-width: 140px;
        }}
    """