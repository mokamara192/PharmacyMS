from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QCheckBox, QComboBox, QGroupBox
)
from PySide6.QtCore import Qt
from utils.logger import get_logger

logger = get_logger(__name__)


class SettingsModule(QWidget):
    """Application settings module"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        """Initialize settings UI"""
        layout = QVBoxLayout()
        
        # Header
        header = QLabel("Application Settings")
        header.setStyleSheet("font-size: 24px; font-weight: bold;")
        layout.addWidget(header)
        
        # General settings group
        general_group = QGroupBox("General Settings")
        general_layout = QVBoxLayout()
        
        # Pharmacy name
        name_layout = QHBoxLayout()
        name_layout.addWidget(QLabel("Pharmacy Name:"))
        self.pharmacy_name_input = QLineEdit()
        self.pharmacy_name_input.setText("My Pharmacy")
        name_layout.addWidget(self.pharmacy_name_input)
        general_layout.addLayout(name_layout)
        
        # Phone number
        phone_layout = QHBoxLayout()
        phone_layout.addWidget(QLabel("Phone Number:"))
        self.phone_input = QLineEdit()
        self.phone_input.setText("+1-555-0100")
        phone_layout.addWidget(self.phone_input)
        general_layout.addLayout(phone_layout)
        
        # Address
        address_layout = QHBoxLayout()
        address_layout.addWidget(QLabel("Address:"))
        self.address_input = QLineEdit()
        self.address_input.setText("123 Main St")
        address_layout.addWidget(self.address_input)
        general_layout.addLayout(address_layout)
        
        general_group.setLayout(general_layout)
        layout.addWidget(general_group)
        
        # Features group
        features_group = QGroupBox("Features")
        features_layout = QVBoxLayout()
        
        # Auto backup
        self.auto_backup_checkbox = QCheckBox("Enable Automatic Backup")
        self.auto_backup_checkbox.setChecked(True)
        features_layout.addWidget(self.auto_backup_checkbox)
        
        # Backup time
        backup_time_layout = QHBoxLayout()
        backup_time_layout.addWidget(QLabel("Backup Time:"))
        self.backup_time_combo = QComboBox()
        self.backup_time_combo.addItems([
            "22:00", "00:00", "02:00", "04:00", "06:00", "08:00",
            "10:00", "12:00", "14:00", "16:00", "18:00", "20:00"
        ])
        self.backup_time_combo.setCurrentText("22:00")
        backup_time_layout.addWidget(self.backup_time_combo)
        features_layout.addLayout(backup_time_layout)
        
        # Expiry warning
        expiry_layout = QHBoxLayout()
        expiry_layout.addWidget(QLabel("Expiry Warning Days:"))
        self.expiry_days_input = QLineEdit()
        self.expiry_days_input.setText("30")
        expiry_layout.addWidget(self.expiry_days_input)
        features_layout.addLayout(expiry_layout)
        
        # Low stock threshold
        stock_layout = QHBoxLayout()
        stock_layout.addWidget(QLabel("Low Stock Threshold:"))
        self.low_stock_input = QLineEdit()
        self.low_stock_input.setText("10")
        stock_layout.addWidget(self.low_stock_input)
        features_layout.addLayout(stock_layout)
        
        features_group.setLayout(features_layout)
        layout.addWidget(features_group)
        
        # Security group
        security_group = QGroupBox("Security")
        security_layout = QVBoxLayout()
        
        # Password policy
        password_layout = QHBoxLayout()
        password_layout.addWidget(QLabel("Minimum Password Length:"))
        self.password_length_input = QLineEdit()
        self.password_length_input.setText("6")
        password_layout.addWidget(self.password_length_input)
        security_layout.addLayout(password_layout)
        
        # Session timeout
        timeout_layout = QHBoxLayout()
        timeout_layout.addWidget(QLabel("Session Timeout (minutes):"))
        self.timeout_input = QLineEdit()
        self.timeout_input.setText("30")
        timeout_layout.addWidget(self.timeout_input)
        security_layout.addLayout(timeout_layout)
        
        security_group.setLayout(security_layout)
        layout.addWidget(security_group)
        
        # Save button
        save_btn = QPushButton("Save Settings")
        save_btn.clicked.connect(self.save_settings)
        layout.addWidget(save_btn)
        
        self.setLayout(layout)
    
    def save_settings(self):
        """Save settings to configuration"""
        # In real implementation, this would save to config.py or database
        # For now, just show a success message
        logger.info("Settings saved successfully")