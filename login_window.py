# frontend/login_window.py
"""
Professional login window with validation and smooth UX
"""
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                              QLineEdit, QComboBox, QPushButton, QMessageBox,
                              QFrame, QSpacerItem, QSizePolicy)
from PyQt5.QtCore import Qt, pyqtSignal, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QFont, QIcon
from styles import *
from api_client import APIClient


class LoginWindow(QWidget):
    """Enhanced login window with backend health check"""
    
    login_success = pyqtSignal(str, str)  # username, role
    
    def __init__(self):
        super().__init__()
        self.api = APIClient()
        self.init_ui()
        self.check_backend_connection()
    
    def init_ui(self):
        self.setWindowTitle("Food Distribution System - Login")
        self.setFixedSize(520, 680)
        self.setStyleSheet(f"""
            QWidget {{
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:1,
                    stop:0 {COLORS['bg_lighter']},
                    stop:1 {COLORS['bg_light']}
                );
            }}
        """)
        
        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(20)
        
        # Add spacer at top
        main_layout.addItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
        
        # Login card
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border-radius: 20px;
                padding: 40px;
            }}
        """)
        card.setGraphicsEffect(create_shadow_effect(25, 6, 0.15))
        
        card_layout = QVBoxLayout()
        card_layout.setSpacing(24)
        
        # Logo/Icon with gradient background
        icon_container = QFrame()
        icon_container.setStyleSheet(f"""
            QFrame {{
                background: {COLORS['primary_gradient']};
                border-radius: 30px;
                padding: 20px;
                max-width: 100px;
                max-height: 100px;
            }}
        """)
        icon_container.setGraphicsEffect(create_shadow_effect(15, 3, 0.2))
        icon_layout = QVBoxLayout()
        
        icon_label = QLabel("🍽️")
        icon_label.setFont(QFont("Arial", 52))
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon_layout.addWidget(icon_label)
        
        icon_container.setLayout(icon_layout)
        
        # Center the icon
        icon_center_layout = QHBoxLayout()
        icon_center_layout.addStretch()
        icon_center_layout.addWidget(icon_container)
        icon_center_layout.addStretch()
        card_layout.addLayout(icon_center_layout)
        
        # Title
        title = QLabel("Food Distribution System")
        title.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(f"color: {COLORS['text_dark']}; letter-spacing: -0.5px; margin-top: 10px;")
        card_layout.addWidget(title)
        
        # Subtitle
        subtitle = QLabel("SDG Goal 2: Zero Hunger")
        subtitle.setFont(QFont("Arial", 13))
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet(f"color: {COLORS['text_light']}; margin-bottom: 10px; font-weight: 500;")
        card_layout.addWidget(subtitle)
        
        # Username section
        username_label = QLabel("Username")
        username_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        username_label.setStyleSheet(f"color: {COLORS['text_dark']};")
        card_layout.addWidget(username_label)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter your name")
        self.username_input.setStyleSheet(INPUT_STYLE)
        self.username_input.setMinimumHeight(45)
        self.username_input.returnPressed.connect(self.handle_login)
        card_layout.addWidget(self.username_input)
        
        # Role section
        role_label = QLabel("I am a")
        role_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        role_label.setStyleSheet(f"color: {COLORS['text_dark']};")
        card_layout.addWidget(role_label)
        
        self.role_combo = QComboBox()
        self.role_combo.addItems(["Beneficiary", "Meal Provider"])
        self.role_combo.setStyleSheet(COMBO_STYLE)
        self.role_combo.setMinimumHeight(45)
        card_layout.addWidget(self.role_combo)
        
        # Connection status
        self.status_label = QLabel("Checking connection...")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet(f"color: {COLORS['text_muted']}; font-size: 11px; margin-top: 5px;")
        card_layout.addWidget(self.status_label)
        
        # Login button
        self.login_btn = QPushButton("Login")
        self.login_btn.setStyleSheet(BUTTON_PRIMARY)
        self.login_btn.setMinimumHeight(50)
        self.login_btn.clicked.connect(self.handle_login)
        card_layout.addWidget(self.login_btn)
        
        # Help text
        help_text = QLabel("First time? Just enter your name and select your role.")
        help_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        help_text.setStyleSheet(f"color: {COLORS['text_muted']}; font-size: 11px; margin-top: 10px;")
        help_text.setWordWrap(True)
        card_layout.addWidget(help_text)
        
        card.setLayout(card_layout)
        main_layout.addWidget(card)
        
        # Add spacer at bottom
        main_layout.addItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
        
        # Footer
        footer = QLabel("© 2025 Food Distribution System | SAKEC")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer.setStyleSheet(f"color: {COLORS['text_muted']}; font-size: 11px; font-weight: 500;")
        main_layout.addWidget(footer)
        
        self.setLayout(main_layout)
        
        # Focus on username input
        self.username_input.setFocus()
    
    def check_backend_connection(self):
        """Check if backend is accessible"""
        if self.api.check_connection():
            self.status_label.setText("✓ Connected to server")
            self.status_label.setStyleSheet(f"color: {COLORS['success']}; font-size: 11px; font-weight: 600;")
            self.login_btn.setEnabled(True)
        else:
            self.status_label.setText("✗ Cannot connect to backend server")
            self.status_label.setStyleSheet(f"color: {COLORS['danger']}; font-size: 11px; font-weight: 600;")
            self.login_btn.setEnabled(False)
            QMessageBox.critical(
                self,
                "Connection Error",
                "Cannot connect to backend server.\n\n"
                "Please ensure:\n"
                "1. Backend server is running (python manage.py runserver)\n"
                "2. Server is accessible at http://127.0.0.1:8000"
            )
    
    def handle_login(self):
        """Validate and process login"""
        username = self.username_input.text().strip()
        role = self.role_combo.currentText().lower()
        
        # Validation
        if not username:
            QMessageBox.warning(
                self, 
                "Validation Error", 
                "Please enter your name"
            )
            self.username_input.setFocus()
            return
        
        if len(username) < 2:
            QMessageBox.warning(
                self,
                "Validation Error",
                "Username must be at least 2 characters"
            )
            self.username_input.setFocus()
            return
        
        # Remove special characters
        if not username.replace(" ", "").isalnum():
            QMessageBox.warning(
                self,
                "Validation Error",
                "Username can only contain letters, numbers, and spaces"
            )
            self.username_input.setFocus()
            return
        
        # Successful login
        self.login_success.emit(username, role)
        
        # Fade out animation
        self.fade_out()
    
    def fade_out(self):
        """Smooth fade out animation"""
        self.animation = QPropertyAnimation(self, b"windowOpacity")
        self.animation.setDuration(300)
        self.animation.setStartValue(1)
        self.animation.setEndValue(0)
        self.animation.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self.animation.finished.connect(self.close)
        self.animation.start()
    
    def keyPressEvent(self, event):
        """Handle escape key"""
        if event.key() == Qt.Key.Key_Escape:
            self.close()