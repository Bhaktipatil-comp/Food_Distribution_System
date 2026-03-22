# frontend/provider_window.py
"""
Premium provider dashboard with form validation and meal management
"""
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
                              QLineEdit, QSpinBox, QTimeEdit, QPushButton, 
                              QLabel, QMessageBox, QTableWidget, QTableWidgetItem,
                              QHeaderView, QGroupBox, QFrame, QTabWidget, QSpacerItem, QSizePolicy)
from PyQt5.QtCore import QTime, Qt, QTimer
from PyQt5.QtGui import QFont, QColor
from styles import *
from api_client import APIClient


class ProviderWindow(QWidget):
    """Professional meal provider dashboard"""
    
    def __init__(self, username: str):
        super().__init__()
        self.username = username
        self.api = APIClient()
        self.init_ui()
        self.load_my_meals()
    
    def init_ui(self):
        self.setWindowTitle(f"Provider Dashboard - {self.username}")
        self.setGeometry(50, 50, 1200, 750)
        self.setStyleSheet(f"background-color: {COLORS['bg_light']};")
        
        # Main layout
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # ========== HEADER SECTION ==========
        header_frame = QFrame()
        header_frame.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border-radius: 16px;
                padding: 24px;
            }}
        """)
        header_frame.setGraphicsEffect(create_shadow_effect())
        
        header_layout = QHBoxLayout()
        
        # Welcome section
        welcome_layout = QVBoxLayout()
        welcome_label = QLabel(f"Welcome, {self.username}! 🍲")
        welcome_label.setFont(QFont("Arial", 22, QFont.Weight.Bold))
        welcome_label.setStyleSheet(f"color: {COLORS['text_dark']}; letter-spacing: -0.5px;")
        welcome_layout.addWidget(welcome_label)
        
        subtitle = QLabel("Manage your meal contributions and help fight hunger")
        subtitle.setStyleSheet(f"color: {COLORS['text_light']}; font-size: 14px; margin-top: 5px;")
        welcome_layout.addWidget(subtitle)
        
        header_layout.addLayout(welcome_layout)
        header_layout.addStretch()
        
        # Stats cards
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(15)
        
        # Total meals posted
        self.total_meals_card = self.create_stat_card("0", "Total Meals", 'secondary')
        stats_layout.addWidget(self.total_meals_card)
        
        # Total servings
        self.total_servings_card = self.create_stat_card("0", "Total Servings", 'accent')
        stats_layout.addWidget(self.total_servings_card)
        
        # Total claims
        self.total_claims_card = self.create_stat_card("0", "Total Claims", 'success')
        stats_layout.addWidget(self.total_claims_card)
        
        header_layout.addLayout(stats_layout)
        
        header_frame.setLayout(header_layout)
        layout.addWidget(header_frame)
        
        # ========== TAB WIDGET ==========
        tabs = QTabWidget()
        tabs.setStyleSheet(TAB_STYLE)
        
        # Add Meal Tab
        add_meal_tab = self.create_add_meal_tab()
        tabs.addTab(add_meal_tab, "➕ Add New Meal")
        
        # My Meals Tab
        my_meals_tab = self.create_my_meals_tab()
        tabs.addTab(my_meals_tab, "📋 My Meals")
        
        layout.addWidget(tabs)
        
        # ========== STATUS BAR ==========
        self.status_bar = QLabel("Ready to add meals")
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
    
    def create_stat_card(self, value, label, color):
        """Create statistics card with gradient"""
        card = QFrame()
        card.setStyleSheet(get_stat_card_gradient(color))
        card.setGraphicsEffect(create_shadow_effect(15, 3, 0.2))
        
        card_layout = QVBoxLayout()
        
        value_label = QLabel(value)
        value_label.setFont(QFont("Arial", 28, QFont.Weight.Bold))
        value_label.setStyleSheet("color: white;")
        value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(value_label)
        
        desc_label = QLabel(label)
        desc_label.setStyleSheet("color: white; font-size: 12px; font-weight: 600; letter-spacing: 0.5px;")
        desc_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(desc_label)
        
        card.setLayout(card_layout)
        card.value_label = value_label  # Store for updates
        
        return card
    
    def create_add_meal_tab(self):
        """Create add meal form tab"""
        tab = QWidget()
        tab_layout = QVBoxLayout()
        tab_layout.setContentsMargins(20, 20, 20, 20)
        tab_layout.setSpacing(20)
        
        # Form container
        form_container = QFrame()
        form_container.setStyleSheet(CARD_ELEVATED)
        form_container.setGraphicsEffect(create_shadow_effect())
        
        form_main_layout = QVBoxLayout()
        
        # Form title
        form_title = QLabel("📝 Add New Meal Distribution")
        form_title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        form_title.setStyleSheet(f"color: {COLORS['text_dark']}; letter-spacing: -0.3px;")
        form_main_layout.addWidget(form_title)
        
        form_subtitle = QLabel("Fill in the details to post a new meal for the community")
        form_subtitle.setStyleSheet(f"color: {COLORS['text_light']}; font-size: 13px; margin-bottom: 20px;")
        form_main_layout.addWidget(form_subtitle)
        
        # Form fields
        form_layout = QFormLayout()
        form_layout.setSpacing(18)
        form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        form_layout.setVerticalSpacing(18)
        
        # Meal name
        meal_name_label = QLabel("Meal Name *")
        meal_name_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        meal_name_label.setStyleSheet(f"color: {COLORS['text_dark']};")
        self.meal_name_input = QLineEdit()
        self.meal_name_input.setPlaceholderText("e.g., Vegetable Biryani, Dal Rice, etc.")
        self.meal_name_input.setStyleSheet(INPUT_STYLE)
        self.meal_name_input.setMinimumHeight(45)
        form_layout.addRow(meal_name_label, self.meal_name_input)
        
        # Quantity
        quantity_label = QLabel("Quantity (servings) *")
        quantity_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        quantity_label.setStyleSheet(f"color: {COLORS['text_dark']};")
        self.quantity_input = QSpinBox()
        self.quantity_input.setRange(1, 10000)
        self.quantity_input.setValue(50)
        self.quantity_input.setSuffix(" servings")
        self.quantity_input.setStyleSheet(INPUT_STYLE)
        self.quantity_input.setMinimumHeight(45)
        form_layout.addRow(quantity_label, self.quantity_input)
        
        # Serving time
        time_label = QLabel("Serving Time *")
        time_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        time_label.setStyleSheet(f"color: {COLORS['text_dark']};")
        self.time_input = QTimeEdit()
        self.time_input.setTime(QTime.currentTime())
        self.time_input.setDisplayFormat("hh:mm AP")
        self.time_input.setStyleSheet(INPUT_STYLE)
        self.time_input.setMinimumHeight(45)
        form_layout.addRow(time_label, self.time_input)
        
        # Location
        location_label = QLabel("Location *")
        location_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        location_label.setStyleSheet(f"color: {COLORS['text_dark']};")
        self.location_input = QLineEdit()
        self.location_input.setPlaceholderText("e.g., Community Hall, 123 Main Street")
        self.location_input.setStyleSheet(INPUT_STYLE)
        self.location_input.setMinimumHeight(45)
        form_layout.addRow(location_label, self.location_input)
        
        form_main_layout.addLayout(form_layout)
        
        # Required fields note
        required_note = QLabel("* Required fields")
        required_note.setStyleSheet(f"color: {COLORS['text_muted']}; font-size: 11px; margin-top: 10px;")
        form_main_layout.addWidget(required_note)
        
        # Buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(12)
        button_layout.addStretch()
        
        self.clear_btn = QPushButton("🗑️ Clear Form")
        self.clear_btn.setStyleSheet(BUTTON_DANGER)
        self.clear_btn.clicked.connect(self.clear_form)
        button_layout.addWidget(self.clear_btn)
        
        self.add_btn = QPushButton("➕ Post Meal")
        self.add_btn.setStyleSheet(BUTTON_SECONDARY)
        self.add_btn.clicked.connect(self.add_meal)
        button_layout.addWidget(self.add_btn)
        
        form_main_layout.addLayout(button_layout)
        
        form_container.setLayout(form_main_layout)
        tab_layout.addWidget(form_container)
        
        tab_layout.addStretch()
        tab.setLayout(tab_layout)
        
        return tab
    
    def create_my_meals_tab(self):
        """Create my meals management tab"""
        tab = QWidget()
        tab_layout = QVBoxLayout()
        tab_layout.setContentsMargins(20, 20, 20, 20)
        tab_layout.setSpacing(15)
        
        # Table header
        table_header_layout = QHBoxLayout()
        
        meals_label = QLabel("📋 Your Posted Meals")
        meals_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        meals_label.setStyleSheet(f"color: {COLORS['text_dark']};")
        table_header_layout.addWidget(meals_label)
        
        table_header_layout.addStretch()
        
        # Refresh button
        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.setStyleSheet(BUTTON_SMALL)
        refresh_btn.clicked.connect(self.load_my_meals)
        table_header_layout.addWidget(refresh_btn)
        
        tab_layout.addLayout(table_header_layout)
        
        # Table container
        table_container = QFrame()
        table_container.setStyleSheet(CARD_ELEVATED)
        table_container.setGraphicsEffect(create_shadow_effect())
        
        table_layout_inner = QVBoxLayout()
        
        self.meals_table = QTableWidget()
        self.meals_table.setColumnCount(7)
        self.meals_table.setHorizontalHeaderLabels([
            "Meal Name", "Quantity", "Serving Time", 
            "Location", "Status", "Claims", "Posted On"
        ])
        
        self.meals_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.meals_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.meals_table.setAlternatingRowColors(True)
        self.meals_table.setStyleSheet(TABLE_STYLE)
        self.meals_table.verticalHeader().setVisible(False)
        self.meals_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        
        table_layout_inner.addWidget(self.meals_table)
        table_container.setLayout(table_layout_inner)
        tab_layout.addWidget(table_container)
        
        tab.setLayout(tab_layout)
        
        return tab
    
    def add_meal(self):
        """Add new meal with validation"""
        meal_name = self.meal_name_input.text().strip()
        quantity = self.quantity_input.value()
        serving_time = self.time_input.time().toString("HH:mm:ss")
        location = self.location_input.text().strip()
        
        # Validation
        if not meal_name:
            QMessageBox.warning(self, "Validation Error", "Please enter meal name")
            self.meal_name_input.setFocus()
            return
        
        if not location:
            QMessageBox.warning(self, "Validation Error", "Please enter location")
            self.location_input.setFocus()
            return
        
        if len(meal_name) < 3:
            QMessageBox.warning(self, "Validation Error", "Meal name must be at least 3 characters")
            self.meal_name_input.setFocus()
            return
        
        # Confirmation
        reply = QMessageBox.question(
            self,
            "Confirm Post",
            f"Post this meal for the community?\n\n"
            f"Meal: {meal_name}\n"
            f"Quantity: {quantity} servings\n"
            f"Time: {serving_time}\n"
            f"Location: {location}",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.No:
            return
        
        try:
            self.status_bar.setText("Posting meal...")
            self.add_btn.setEnabled(False)
            
            meal_data = {
                "meal_name": meal_name,
                "quantity": quantity,
                "serving_time": serving_time,
                "location": location,
                "provider_name": self.username,
                "is_active": True
            }
            
            result = self.api.add_meal(meal_data)
            
            if result:
                QMessageBox.information(
                    self,
                    "✅ Success",
                    f"Meal '{meal_name}' posted successfully!\n\n"
                    f"Thank you for your contribution to fighting hunger."
                )
                
                self.clear_form()
                self.load_my_meals()
                self.status_bar.setText("Meal posted successfully!")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to post meal:\n{str(e)}")
            self.status_bar.setText("Failed to post meal")
        
        finally:
            self.add_btn.setEnabled(True)
    
    def clear_form(self):
        """Clear all form inputs"""
        self.meal_name_input.clear()
        self.quantity_input.setValue(50)
        self.time_input.setTime(QTime.currentTime())
        self.location_input.clear()
        self.meal_name_input.setFocus()
    
    def load_my_meals(self):
        """Load provider's posted meals"""
        try:
            self.status_bar.setText("Loading your meals...")
            
            all_meals = self.api.get_all_meals()
            my_meals = [m for m in all_meals if m['provider_name'] == self.username]
            
            self.display_meals(my_meals)
            self.update_stats(my_meals)
            
            self.status_bar.setText(f"Loaded {len(my_meals)} meals")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load meals:\n{str(e)}")
            self.status_bar.setText("Error loading meals")
    
    def display_meals(self, meals):
        """Display meals in table"""
        self.meals_table.setRowCount(len(meals))
        
        for row, meal in enumerate(meals):
            # Meal name
            name_item = QTableWidgetItem(meal['meal_name'])
            name_item.setFont(QFont("Arial", 12, QFont.Weight.Bold))
            self.meals_table.setItem(row, 0, name_item)
            
            # Quantity
            qty_item = QTableWidgetItem(f"{meal['quantity']}")
            qty_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.meals_table.setItem(row, 1, qty_item)
            
            # Serving time
            time_item = QTableWidgetItem(meal['serving_time'])
            time_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.meals_table.setItem(row, 2, time_item)
            
            # Location
            self.meals_table.setItem(row, 3, QTableWidgetItem(meal['location']))
            
            # Status
            status = "Active" if meal['is_active'] and meal['quantity'] > 0 else "Inactive"
            status_item = QTableWidgetItem(status)
            status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            status_item.setFont(QFont("Arial", 11, QFont.Weight.Bold))
            
            if status == "Active":
                status_item.setForeground(QColor(COLORS['success']))
            else:
                status_item.setForeground(QColor(COLORS['text_muted']))
            
            self.meals_table.setItem(row, 4, status_item)
            
            # Claims
            claims_item = QTableWidgetItem(f"{meal['claims_count']} claimed")
            claims_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.meals_table.setItem(row, 5, claims_item)
            
            # Posted on
            from datetime import datetime
            posted_date = datetime.fromisoformat(meal['created_at'].replace('Z', '+00:00'))
            date_item = QTableWidgetItem(posted_date.strftime('%b %d, %Y'))
            date_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.meals_table.setItem(row, 6, date_item)
    
    def update_stats(self, meals):
        """Update statistics cards"""
        total_meals = len(meals)
        total_servings = sum(m['quantity'] for m in meals)
        total_claims = sum(m['claims_count'] for m in meals)
        
        self.total_meals_card.value_label.setText(str(total_meals))
        self.total_servings_card.value_label.setText(str(total_servings))
        self.total_claims_card.value_label.setText(str(total_claims))