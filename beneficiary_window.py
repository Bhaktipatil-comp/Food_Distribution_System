# frontend/beneficiary_window.py
"""
Premium beneficiary dashboard with smooth UX and real-time updates
"""
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, 
                              QTableWidgetItem, QPushButton, QLabel, QMessageBox,
                              QHeaderView, QFrame, QLineEdit, QSpacerItem, QSizePolicy)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QColor
from styles import *
from api_client import APIClient


class BeneficiaryWindow(QWidget):
    """Professional beneficiary dashboard"""
    
    def __init__(self, username: str):
        super().__init__()
        self.username = username
        self.api = APIClient()
        self.selected_meal_id = None
        self.auto_refresh_enabled = True
        
        self.init_ui()
        self.load_meals()
        self.setup_auto_refresh()
    
    def init_ui(self):
        self.setWindowTitle(f"Beneficiary Dashboard - {self.username}")
        self.setGeometry(100, 50, 1100, 700)
        self.setStyleSheet(f"background-color: {COLORS['bg_light']};")
        
        # Main layout
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # ========== HEADER SECTION ==========
        header_frame = QFrame()
        header_frame.setStyleSheet(CARD_ELEVATED)
        header_frame.setGraphicsEffect(create_shadow_effect())
        
        header_layout = QHBoxLayout()
        
        # Welcome message
        welcome_layout = QVBoxLayout()
        welcome_label = QLabel(f"Welcome back, {self.username}! 👋")
        welcome_label.setFont(QFont("Arial", 22, QFont.Weight.Bold))
        welcome_label.setStyleSheet(f"color: {COLORS['text_dark']}; letter-spacing: -0.5px;")
        welcome_layout.addWidget(welcome_label)
        
        subtitle = QLabel("Browse and claim available meals from our community")
        subtitle.setStyleSheet(f"color: {COLORS['text_light']}; font-size: 14px; margin-top: 5px;")
        welcome_layout.addWidget(subtitle)
        
        header_layout.addLayout(welcome_layout)
        header_layout.addStretch()
        
        # Stats card
        stats_frame = QFrame()
        stats_frame.setStyleSheet(get_stat_card_gradient('primary'))
        stats_frame.setGraphicsEffect(create_shadow_effect(15, 3, 0.2))
        stats_layout = QVBoxLayout()
        
        self.available_count_label = QLabel("0")
        self.available_count_label.setFont(QFont("Arial", 28, QFont.Weight.Bold))
        self.available_count_label.setStyleSheet("color: white;")
        self.available_count_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        stats_layout.addWidget(self.available_count_label)
        
        stats_desc = QLabel("Available Meals")
        stats_desc.setStyleSheet("color: white; font-size: 12px; font-weight: 600; letter-spacing: 0.5px;")
        stats_desc.setAlignment(Qt.AlignmentFlag.AlignCenter)
        stats_layout.addWidget(stats_desc)
        
        stats_frame.setLayout(stats_layout)
        header_layout.addWidget(stats_frame)
        
        header_frame.setLayout(header_layout)
        layout.addWidget(header_frame)
        
        # ========== SEARCH SECTION ==========
        search_frame = QFrame()
        search_frame.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border-radius: 12px;
                padding: 16px;
            }}
        """)
        search_frame.setGraphicsEffect(create_shadow_effect(10, 2, 0.1))
        
        search_layout = QHBoxLayout()
        
        search_icon = QLabel("🔍")
        search_icon.setFont(QFont("Arial", 18))
        search_layout.addWidget(search_icon)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search meals by name or location...")
        self.search_input.setStyleSheet(SEARCH_INPUT_STYLE)
        self.search_input.textChanged.connect(self.filter_meals)
        search_layout.addWidget(self.search_input)
        
        search_frame.setLayout(search_layout)
        layout.addWidget(search_frame)
        
        # ========== MEALS TABLE SECTION ==========
        table_label = QLabel("📋 Available Meals")
        table_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        table_label.setStyleSheet(f"color: {COLORS['text_dark']};")
        layout.addWidget(table_label)
        
        # Table container
        table_container = QFrame()
        table_container.setStyleSheet(CARD_ELEVATED)
        table_container.setGraphicsEffect(create_shadow_effect())
        
        table_layout = QVBoxLayout()
        
        self.meals_table = QTableWidget()
        self.meals_table.setColumnCount(7)
        self.meals_table.setHorizontalHeaderLabels([
            "ID", "Meal Name", "Quantity", "Serving Time", 
            "Location", "Provider", "Status"
        ])
        
        # Hide ID column
        self.meals_table.setColumnHidden(0, True)
        
        # Configure table
        self.meals_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.meals_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.meals_table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.meals_table.setAlternatingRowColors(True)
        self.meals_table.setStyleSheet(TABLE_STYLE)
        self.meals_table.verticalHeader().setVisible(False)
        self.meals_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        
        # Row selection
        self.meals_table.itemSelectionChanged.connect(self.on_selection_changed)
        self.meals_table.doubleClicked.connect(self.claim_meal)
        
        table_layout.addWidget(self.meals_table)
        table_container.setLayout(table_layout)
        layout.addWidget(table_container)
        
        # ========== ACTION BUTTONS SECTION ==========
        button_layout = QHBoxLayout()
        button_layout.setSpacing(12)
        
        # Auto-refresh toggle
        self.auto_refresh_btn = QPushButton("🔄 Auto-Refresh: ON")
        self.auto_refresh_btn.setStyleSheet(BUTTON_SMALL)
        self.auto_refresh_btn.clicked.connect(self.toggle_auto_refresh)
        button_layout.addWidget(self.auto_refresh_btn)
        
        # Refresh button
        self.refresh_btn = QPushButton("🔄 Refresh Now")
        self.refresh_btn.setStyleSheet(BUTTON_SECONDARY)
        self.refresh_btn.clicked.connect(self.load_meals)
        button_layout.addWidget(self.refresh_btn)
        
        button_layout.addStretch()
        
        # Last updated label
        self.last_updated_label = QLabel("Last updated: Never")
        self.last_updated_label.setStyleSheet(f"color: {COLORS['text_muted']}; font-size: 11px;")
        button_layout.addWidget(self.last_updated_label)
        
        button_layout.addStretch()
        
        # Claim button
        self.claim_btn = QPushButton("✅ Claim Selected Meal")
        self.claim_btn.setStyleSheet(BUTTON_PRIMARY)
        self.claim_btn.clicked.connect(self.claim_meal)
        self.claim_btn.setEnabled(False)
        button_layout.addWidget(self.claim_btn)
        
        layout.addLayout(button_layout)
        
        # ========== STATUS BAR ==========
        self.status_bar = QLabel("Ready")
        self.status_bar.setStyleSheet(f"""
            QLabel {{
                background-color: {COLORS['bg_lighter']};
                padding: 10px 16px;
                border-radius: 8px;
                color: {COLORS['text_medium']};
                font-size: 12px;
                font-weight: 500;
            }}
        """)
        layout.addWidget(self.status_bar)
        
        self.setLayout(layout)
    
    def load_meals(self):
        """Load available meals from backend"""
        try:
            self.status_bar.setText("Loading meals...")
            meals = self.api.get_active_meals()
            
            self.all_meals = meals  # Store for filtering
            self.display_meals(meals)
            
            # Update stats
            self.available_count_label.setText(str(len(meals)))
            
            # Update last updated time
            from datetime import datetime
            self.last_updated_label.setText(f"Last updated: {datetime.now().strftime('%I:%M:%S %p')}")
            
            self.status_bar.setText(f"Loaded {len(meals)} available meals")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load meals:\n{str(e)}")
            self.status_bar.setText("Error loading meals")
    
    def display_meals(self, meals):
        """Display meals in table"""
        self.meals_table.setRowCount(len(meals))
        
        for row, meal in enumerate(meals):
            # ID (hidden)
            self.meals_table.setItem(row, 0, QTableWidgetItem(str(meal['id'])))
            
            # Meal name
            name_item = QTableWidgetItem(meal['meal_name'])
            name_item.setFont(QFont("Arial", 12, QFont.Weight.Bold))
            self.meals_table.setItem(row, 1, name_item)
            
            # Quantity
            qty_item = QTableWidgetItem(f"{meal['quantity']} servings")
            qty_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.meals_table.setItem(row, 2, qty_item)
            
            # Serving time
            time_item = QTableWidgetItem(meal['serving_time'])
            time_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.meals_table.setItem(row, 3, time_item)
            
            # Location
            location_item = QTableWidgetItem(f"📍 {meal['location']}")
            self.meals_table.setItem(row, 4, location_item)
            
            # Provider
            provider_item = QTableWidgetItem(f"👤 {meal['provider_name']}")
            self.meals_table.setItem(row, 5, provider_item)
            
            # Status
            status = "Available" if meal['is_active'] and meal['quantity'] > 0 else "Unavailable"
            status_item = QTableWidgetItem(status)
            status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            
            if status == "Available":
                status_item.setForeground(QColor(COLORS['success']))
                status_item.setFont(QFont("Arial", 11, QFont.Weight.Bold))
            else:
                status_item.setForeground(QColor(COLORS['text_muted']))
            
            self.meals_table.setItem(row, 6, status_item)
        
        # Resize columns to content
        self.meals_table.resizeColumnsToContents()
    
    def filter_meals(self):
        """Filter meals based on search input"""
        search_text = self.search_input.text().lower()
        
        if not search_text:
            self.display_meals(self.all_meals)
            return
        
        filtered_meals = [
            meal for meal in self.all_meals
            if search_text in meal['meal_name'].lower() or 
               search_text in meal['location'].lower() or
               search_text in meal['provider_name'].lower()
        ]
        
        self.display_meals(filtered_meals)
        self.status_bar.setText(f"Found {len(filtered_meals)} meals matching '{search_text}'")
    
    def on_selection_changed(self):
        """Handle table selection"""
        selected = self.meals_table.currentRow()
        if selected >= 0:
            self.selected_meal_id = int(self.meals_table.item(selected, 0).text())
            self.claim_btn.setEnabled(True)
        else:
            self.selected_meal_id = None
            self.claim_btn.setEnabled(False)
    
    def claim_meal(self):
        """Claim selected meal"""
        if not self.selected_meal_id:
            QMessageBox.warning(self, "No Selection", "Please select a meal to claim")
            return
        
        row = self.meals_table.currentRow()
        meal_name = self.meals_table.item(row, 1).text()
        location = self.meals_table.item(row, 4).text().replace("📍 ", "")
        time = self.meals_table.item(row, 3).text()
        
        # Confirmation dialog
        reply = QMessageBox.question(
            self,
            "Confirm Claim",
            f"Do you want to claim this meal?\n\n"
            f"Meal: {meal_name}\n"
            f"Location: {location}\n"
            f"Time: {time}\n\n"
            f"Please arrive on time to collect your meal.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.No:
            return
        
        try:
            self.status_bar.setText("Claiming meal...")
            self.claim_btn.setEnabled(False)
            
            self.api.claim_meal(self.selected_meal_id, self.username)
            
            # Success message
            QMessageBox.information(
                self,
                "✅ Claim Successful",
                f"You have successfully claimed:\n\n"
                f"📋 {meal_name}\n"
                f"📍 {location}\n"
                f"🕐 {time}\n\n"
                f"Please save this information and arrive on time!"
            )
            
            # Show QR code if available
            try:
                from qr_window import QRCodeWindow
                self.qr_window = QRCodeWindow(self.selected_meal_id, meal_name, self.username)
                self.qr_window.show()
            except ImportError:
                pass  # QR feature optional
            
            # Reload meals
            self.load_meals()
            self.status_bar.setText("Meal claimed successfully!")
            
        except Exception as e:
            QMessageBox.critical(self, "Claim Failed", str(e))
            self.status_bar.setText("Failed to claim meal")
            self.claim_btn.setEnabled(True)
    
    def setup_auto_refresh(self):
        """Setup automatic refresh timer"""
        self.refresh_timer = QTimer()
        self.refresh_timer.timeout.connect(self.load_meals)
        self.refresh_timer.start(30000)  # Refresh every 30 seconds
    
    def toggle_auto_refresh(self):
        """Toggle auto-refresh on/off"""
        self.auto_refresh_enabled = not self.auto_refresh_enabled
        
        if self.auto_refresh_enabled:
            self.refresh_timer.start(30000)
            self.auto_refresh_btn.setText("🔄 Auto-Refresh: ON")
        else:
            self.refresh_timer.stop()
            self.auto_refresh_btn.setText("🔄 Auto-Refresh: OFF")
    
    def closeEvent(self, event):
        """Clean up on close"""
        if hasattr(self, 'refresh_timer'):
            self.refresh_timer.stop()
        event.accept()