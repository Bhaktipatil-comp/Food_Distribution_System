# frontend/leaderboard_window.py
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, 
                              QTableWidgetItem, QLabel, QPushButton, QHeaderView)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor
from api_client import APIClient


class LeaderboardWindow(QWidget):
    """Display top meal providers leaderboard"""
    
    def __init__(self):
        super().__init__()
        self.api = APIClient()
        self.init_ui()
        self.load_leaderboard()
    
    def init_ui(self):
        self.setWindowTitle("Provider Leaderboard - Top Contributors")
        self.setGeometry(100, 100, 800, 600)
        
        layout = QVBoxLayout()
        
        # Header
        header = QLabel("🏆 Top Meal Providers")
        header.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(header)
        
        subtitle = QLabel("Recognizing our community heroes fighting hunger")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #666; font-size: 14px; margin-bottom: 20px;")
        layout.addWidget(subtitle)
        
        # Leaderboard table
        self.leaderboard_table = QTableWidget()
        self.leaderboard_table.setColumnCount(5)
        self.leaderboard_table.setHorizontalHeaderLabels([
            "Rank", "Provider Name", "Meals Posted", "Total Servings", "Claims"
        ])
        self.leaderboard_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.leaderboard_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )
        layout.addWidget(self.leaderboard_table)
        
        # Buttons
        btn_layout = QHBoxLayout()
        
        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.clicked.connect(self.load_leaderboard)
        btn_layout.addWidget(refresh_btn)
        
        close_btn = QPushButton("Close")
        close_btn.clicked.connect(self.close)
        btn_layout.addWidget(close_btn)
        
        layout.addLayout(btn_layout)
        self.setLayout(layout)
    
    def load_leaderboard(self):
        """Load and display provider rankings"""
        meals = self.api.get_all_meals()
        
        # Aggregate data by provider
        provider_stats = {}
        for meal in meals:
            provider = meal['provider_name']
            if provider not in provider_stats:
                provider_stats[provider] = {
                    'meals_count': 0,
                    'total_servings': 0,
                    'total_claims': 0
                }
            
            provider_stats[provider]['meals_count'] += 1
            provider_stats[provider]['total_servings'] += meal['quantity']
            provider_stats[provider]['total_claims'] += meal['claims_count']
        
        # Sort by meals count
        sorted_providers = sorted(
            provider_stats.items(), 
            key=lambda x: x[1]['meals_count'], 
            reverse=True
        )
        
        self.display_leaderboard(sorted_providers)
    
    def display_leaderboard(self, providers):
        """Display sorted leaderboard"""
        self.leaderboard_table.setRowCount(len(providers))
        
        for row, (provider_name, stats) in enumerate(providers):
            # Rank
            rank_item = QTableWidgetItem(f"#{row + 1}")
            rank_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            
            # Add medal emoji for top 3
            if row == 0:
                rank_item.setText("🥇 #1")
                rank_item.setBackground(QColor(255, 215, 0, 50))  # Gold
            elif row == 1:
                rank_item.setText("🥈 #2")
                rank_item.setBackground(QColor(192, 192, 192, 50))  # Silver
            elif row == 2:
                rank_item.setText("🥉 #3")
                rank_item.setBackground(QColor(205, 127, 50, 50))  # Bronze
            
            self.leaderboard_table.setItem(row, 0, rank_item)
            
            # Provider name
            name_item = QTableWidgetItem(provider_name)
            if row < 3:
                name_item.setFont(QFont("Arial", 10, QFont.Weight.Bold))
            self.leaderboard_table.setItem(row, 1, name_item)
            
            # Stats
            self.leaderboard_table.setItem(
                row, 2, QTableWidgetItem(str(stats['meals_count']))
            )
            self.leaderboard_table.setItem(
                row, 3, QTableWidgetItem(str(stats['total_servings']))
            )
            self.leaderboard_table.setItem(
                row, 4, QTableWidgetItem(str(stats['total_claims']))
            )