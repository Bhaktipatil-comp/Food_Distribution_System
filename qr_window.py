# frontend/qr_window.py
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QPushButton, 
                              QMessageBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap, QFont
import qrcode
from io import BytesIO


class QRCodeWindow(QWidget):
    """Display QR code for meal pickup verification"""
    
    def __init__(self, meal_id: int, meal_name: str, username: str):
        super().__init__()
        self.meal_id = meal_id
        self.meal_name = meal_name
        self.username = username
        self.init_ui()
        self.generate_qr()
    
    def init_ui(self):
        self.setWindowTitle("Meal Pickup QR Code")
        self.setFixedSize(400, 550)
        
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Title
        title = QLabel("🎫 Your Meal Pickup Code")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        # Meal info
        info = QLabel(f"Meal: {self.meal_name}\nClaimed by: {self.username}")
        info.setAlignment(Qt.AlignmentFlag.AlignCenter)
        info.setStyleSheet("color: #666; margin: 10px;")
        layout.addWidget(info)
        
        # QR Code placeholder
        self.qr_label = QLabel()
        self.qr_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.qr_label)
        
        # Instructions
        instructions = QLabel(
            "Show this QR code at pickup location\n"
            "Screenshot this for your records"
        )
        instructions.setAlignment(Qt.AlignmentFlag.AlignCenter)
        instructions.setStyleSheet("color: #888; font-size: 12px; margin: 10px;")
        layout.addWidget(instructions)
        
        # Close button
        close_btn = QPushButton("Close")
        close_btn.clicked.connect(self.close)
        layout.addWidget(close_btn)
        
        self.setLayout(layout)
    
    def generate_qr(self):
        """Generate QR code with meal claim info"""
        # Create QR data (in production, encrypt this)
        qr_data = f"MEAL_CLAIM:{self.meal_id}:{self.username}"
        
        # Generate QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(qr_data)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Convert PIL image to QPixmap
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        
        pixmap = QPixmap()
        pixmap.loadFromData(buffer.getvalue())
        
        # Scale QR code
        scaled_pixmap = pixmap.scaled(
            300, 300, 
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )
        
        self.qr_label.setPixmap(scaled_pixmap)