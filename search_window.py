# frontend/search_window.py
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, 
                              QComboBox, QPushButton, QTableWidget, 
                              QTableWidgetItem, QLabel, QHeaderView)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from api_client import APIClient


class SearchWindow(QWidget):
    """Advanced search and filter for meals"""
    
    def __init__(self):
        super().__init__()
        self.api = APIClient()
        self.all_meals = []
        self.init_ui()
        self.load_all_meals()
    
    def init_ui(self):
        self.setWindowTitle("Search & Filter Meals")
        self.setGeometry(100, 100, 900, 600)
        
        layout = QVBoxLayout()
        
        # Header
        header = QLabel("🔍 Advanced Meal Search")
        header.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        layout.addWidget(header)
        
        # Search controls
        search_layout = QHBoxLayout()
        
        # Text search
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by meal name or location...")
        self.search_input.textChanged.connect(self.apply_filters)
        search_layout.addWidget(self.search_input)
        
        # Provider filter
        self.provider_filter = QComboBox()
        self.provider_filter.addItem("All Providers")
        self.provider_filter.currentTextChanged.connect(self.apply_filters)
        search_layout.addWidget(self.provider_filter)
        
        # Status filter
        self.status_filter = QComboBox()
        self.status_filter.addItems(["All Status", "Active Only", "Inactive Only"])
        self.status_filter.currentTextChanged.connect(self.apply_filters)
        search_layout.addWidget(self.status_filter)
        
        # Clear button
        clear_btn = QPushButton("Clear Filters")
        clear_btn.clicked.connect(self.clear_filters)
        search_layout.addWidget(clear_btn)
        
        layout.addLayout(search_layout)
        
        # Results count
        self.results_label = QLabel("Results: 0")
        self.results_label.setStyleSheet("color: #666; margin: 5px;")
        layout.addWidget(self.results_label)
        
        # Results table
        self.results_table = QTableWidget()
        self.results_table.setColumnCount(7)
        self.results_table.setHorizontalHeaderLabels([
            "Meal Name", "Provider", "Quantity", "Serving Time", 
            "Location", "Status", "Claims"
        ])
        self.results_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        layout.addWidget(self.results_table)
        
        self.setLayout(layout)
    
    def load_all_meals(self):
        """Load all meals for filtering"""
        self.all_meals = self.api.get_all_meals()
        
        # Populate provider filter
        providers = set(meal['provider_name'] for meal in self.all_meals)
        self.provider_filter.clear()
        self.provider_filter.addItem("All Providers")
        self.provider_filter.addItems(sorted(providers))
        
        self.apply_filters()
    
    def apply_filters(self):
        """Apply search and filter criteria"""
        search_text = self.search_input.text().lower()
        provider = self.provider_filter.currentText()
        status = self.status_filter.currentText()
        
        # Filter meals
        filtered = self.all_meals
        
        # Text search
        if search_text:
            filtered = [
                m for m in filtered 
                if search_text in m['meal_name'].lower() or 
                   search_text in m['location'].lower()
            ]
        
        # Provider filter
        if provider != "All Providers":
            filtered = [m for m in filtered if m['provider_name'] == provider]
        
        # Status filter
        if status == "Active Only":
            filtered = [m for m in filtered if m['is_active'] and m['quantity'] > 0]
        elif status == "Inactive Only":
            filtered = [m for m in filtered if not m['is_active'] or m['quantity'] == 0]
        
        self.display_results(filtered)
    
    def display_results(self, meals):
        """Display filtered results"""
        self.results_label.setText(f"Results: {len(meals)}")
        self.results_table.setRowCount(len(meals))
        
        for row, meal in enumerate(meals):
            self.results_table.setItem(row, 0, QTableWidgetItem(meal['meal_name']))
            self.results_table.setItem(row, 1, QTableWidgetItem(meal['provider_name']))
            self.results_table.setItem(row, 2, QTableWidgetItem(str(meal['quantity'])))
            self.results_table.setItem(row, 3, QTableWidgetItem(meal['serving_time']))
            self.results_table.setItem(row, 4, QTableWidgetItem(meal['location']))
            
            status = "Active" if meal['is_active'] and meal['quantity'] > 0 else "Inactive"
            self.results_table.setItem(row, 5, QTableWidgetItem(status))
            self.results_table.setItem(row, 6, QTableWidgetItem(str(meal['claims_count'])))
    
    def clear_filters(self):
        """Clear all filters"""
        self.search_input.clear()
        self.provider_filter.setCurrentIndex(0)
        self.status_filter.setCurrentIndex(0)