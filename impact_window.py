# frontend/impact_window.py
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFrame)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from api_client import APIClient

class ImpactWindow(QWidget):
    """Display SDG impact statistics"""
    
    def __init__(self):
        super().__init__()
        self.api = APIClient()
        self.init_ui()
        self.load_statistics()
    
    def init_ui(self):
        self.setWindowTitle("Impact Statistics - SDG Goal 2")
        self.setGeometry(100, 100, 700, 500)
        
        layout = QVBoxLayout()
        layout.setSpacing(20)
        
        # Header
        header = QLabel("📊 Impact Dashboard")
        header.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(header)
        
        subtitle = QLabel("Contributing to SDG Goal 2: Zero Hunger")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #666; font-size: 14px;")
        layout.addWidget(subtitle)
        
        layout.addSpacing(20)
        
        # Statistics cards
        stats_layout = QVBoxLayout()
        stats_layout.setSpacing(15)
        
        self.meals_posted_label = self.create_stat_card("0", "Meals Posted Today")
        stats_layout.addWidget(self.meals_posted_label)
        
        self.meals_claimed_label = self.create_stat_card("0", "Meals Claimed Today")
        stats_layout.addWidget(self.meals_claimed_label)
        
        self.active_meals_label = self.create_stat_card("0", "Active Meals Available")
        stats_layout.addWidget(self.active_meals_label)
        
        self.total_servings_label = self.create_stat_card("0", "Total Servings Available")
        stats_layout.addWidget(self.total_servings_label)
        
        layout.addLayout(stats_layout)
        layout.addStretch()
        
        # Refresh button
        self.refresh_btn = QPushButton("🔄 Refresh Statistics")
        self.refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #FF9800;
                color: white;
                padding: 12px;
                font-size: 14px;
                font-weight: bold;
            }
        """)
        self.refresh_btn.clicked.connect(self.load_statistics)
        layout.addWidget(self.refresh_btn)
        
        self.setLayout(layout)
    
    def create_stat_card(self, value: str, label: str) -> QFrame:
        """Create a statistics card"""
        card = QFrame()
        card.setFrameShape(QFrame.Shape.StyledPanel)
        card.setStyleSheet("""
            QFrame {
                background-color: #f5f5f5;
                border-radius: 10px;
                padding: 20px;
            }
        """)
        
        card_layout = QVBoxLayout()
        
        value_label = QLabel(value)
        value_label.setFont(QFont("Arial", 32, QFont.Weight.Bold))
        value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        value_label.setStyleSheet("color: #4CAF50;")
        card_layout.addWidget(value_label)
        
        desc_label = QLabel(label)
        desc_label.setFont(QFont("Arial", 12))
        desc_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        desc_label.setStyleSheet("color: #666;")
        card_layout.addWidget(desc_label)
        
        card.setLayout(card_layout)
        
        # Store value label for updates
        card.value_label = value_label
        
        return card
    
    def load_statistics(self):
        """Fetch and display statistics"""
        stats = self.api.get_statistics()
        
        if stats:
            self.meals_posted_label.value_label.setText(
                str(stats.get('total_meals_posted', 0))
            )
            self.meals_claimed_label.value_label.setText(
                str(stats.get('total_meals_claimed', 0))
            )
            self.active_meals_label.value_label.setText(
                str(stats.get('active_meals', 0))
            )
            self.total_servings_label.value_label.setText(
                str(stats.get('total_servings_available', 0))
            )