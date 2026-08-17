from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QComboBox, QTextEdit, QSpinBox
)
from PySide6.QtCore import Qt


class CustomerDialog(QDialog):
    """Add/Edit customer dialog"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Customer")
        self.setModal(True)
        self.resize(500, 600)
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Personal Information
        personal_group = QVBoxLayout()
        personal_group.addWidget(QLabel("Personal Information"))
        
        # Name
        name_layout = QHBoxLayout()
        name_layout.addWidget(QLabel("First Name:"))
        self.first_name_input = QLineEdit()
        name_layout.addWidget(self.first_name_input)
        
        name_layout.addWidget(QLabel("Last Name:"))
        self.last_name_input = QLineEdit()
        name_layout.addWidget(self.last_name_input)
        personal_group.addLayout(name_layout)
        
        # Contact Info
        contact_layout = QHBoxLayout()
        contact_layout.addWidget(QLabel("Phone:"))
        self.phone_input = QLineEdit()
        contact_layout.addWidget(self.phone_input)
        
        contact_layout.addWidget(QLabel("Email:"))
        self.email_input = QLineEdit()
        contact_layout.addWidget(self.email_input)
        personal_group.addLayout(contact_layout)
        
        # Address
        address_layout = QHBoxLayout()
        address_layout.addWidget(QLabel("Address:"))
        self.address_input = QLineEdit()
        address_layout.addWidget(self.address_input)
        
        address_layout.addWidget(QLabel("City:"))
        self.city_input = QLineEdit()
        address_layout.addWidget(self.city_input)
        personal_group.addLayout(address_layout)
        
        # State and ZIP
        state_zip_layout = QHBoxLayout()
        state_zip_layout.addWidget(QLabel("State:"))
        self.state_input = QLineEdit()
        state_zip_layout.addWidget(self.state_input)
        
        state_zip_layout.addWidget(QLabel("ZIP Code:"))
        self.zip_input = QLineEdit()
        state_zip_layout.addWidget(self.zip_input)
        personal_group.addLayout(state_zip_layout)
        
        layout.addLayout(personal_group)
        
        # Medical Information
        medical_group = QVBoxLayout()
        medical_group.addWidget(QLabel("Medical Information"))
        
        # Date of Birth
        dob_layout = QHBoxLayout()
        dob_layout.addWidget(QLabel("Date of Birth:"))
        self.dob_input = QLineEdit()
        self.dob_input.setPlaceholderText("YYYY-MM-DD")
        dob_layout.addWidget(self.dob_input)
        
        dob_layout.addWidget(QLabel("Gender:"))
        self.gender_combo = QComboBox()
        self.gender_combo.addItems(["M", "F", "Other"])
        dob_layout.addWidget(self.gender_combo)
        medical_group.addLayout(dob_layout)
        
        # Allergies
        allergies_layout = QHBoxLayout()
        allergies_layout.addWidget(QLabel("Allergies:"))
        self.allergies_input = QLineEdit()
        allergies_layout.addWidget(self.allergies_input)
        medical_group.addLayout(allergies_layout)
        
        # Chronic Conditions
        conditions_layout = QHBoxLayout()
        conditions_layout.addWidget(QLabel("Chronic Conditions:"))
        self.conditions_input = QLineEdit()
        conditions_layout.addWidget(self.conditions_input)
        medical_group.addLayout(conditions_layout)
        
        # Emergency Contact
        emergency_layout = QHBoxLayout()
        emergency_layout.addWidget(QLabel("Emergency Contact:"))
        self.emergency_contact_input = QLineEdit()
        emergency_layout.addWidget(self.emergency_contact_input)
        
        emergency_layout.addWidget(QLabel("Emergency Phone:"))
        self.emergency_phone_input = QLineEdit()
        emergency_layout.addWidget(self.emergency_phone_input)
        medical_group.addLayout(emergency_layout)
        
        layout.addLayout(medical_group)
        
        # Insurance Information
        insurance_group = QVBoxLayout()
        insurance_group.addWidget(QLabel("Insurance Information"))
        
        insurance_layout = QHBoxLayout()
        insurance_layout.addWidget(QLabel("Provider:"))
        self.insurance_provider_input = QLineEdit()
        insurance_layout.addWidget(self.insurance_provider_input)
        
        insurance_layout.addWidget(QLabel("ID:"))
        self.insurance_id_input = QLineEdit()
        insurance_layout.addWidget(self.insurance_id_input)
        insurance_group.addLayout(insurance_layout)
        
        group_layout = QHBoxLayout()
        group_layout.addWidget(QLabel("Group:"))
        self.insurance_group_input = QLineEdit()
        group_layout.addWidget(self.insurance_group_input)
        insurance_group.addLayout(group_layout)
        
        layout.addLayout(insurance_group)
        
        # Credit Information
        credit_group = QVBoxLayout()
        credit_group.addWidget(QLabel("Credit Information"))
        
        credit_layout = QHBoxLayout()
        credit_layout.addWidget(QLabel("Credit Limit:"))
        self.credit_limit_input = QLineEdit()
        credit_layout.addWidget(self.credit_limit_input)
        
        credit_layout.addWidget(QLabel("Credit Used:"))
        self.credit_used_input = QLineEdit()
        credit_layout.addWidget(self.credit_used_input)
        credit_group.addLayout(credit_layout)
        
        layout.addLayout(credit_group)
        
        # Buttons
        button_layout = QHBoxLayout()
        self.save_btn = QPushButton("Save")
        self.cancel_btn = QPushButton("Cancel")
        button_layout.addWidget(self.save_btn)
        button_layout.addWidget(self.cancel_btn)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
        # Connect signals
        self.save_btn.clicked.connect(self.accept)
        self.cancel_btn.clicked.connect(self.reject)
    
    def get_customer_data(self):
        """Get customer data from form"""
        return {
            'name': f"{self.first_name_input.text()} {self.last_name_input.text()}",
            'phone': self.phone_input.text(),
            'email': self.email_input.text(),
            'address': self.address_input.text(),
            'city': self.city_input.text(),
            'state': self.state_input.text(),
            'postal_code': self.zip_input.text(),
            'allergies': self.allergies_input.text(),
            'chronic_conditions': self.conditions_input.text(),
            'emergency_contact': self.emergency_contact_input.text(),
            'emergency_phone': self.emergency_phone_input.text(),
            'insurance_provider': self.insurance_provider_input.text(),
            'insurance_id': self.insurance_id_input.text(),
            'insurance_group': self.insurance_group_input.text(),
            'credit_limit': float(self.credit_limit_input.text()) if self.credit_limit_input.text() else 0.0,
            'credit_used': float(self.credit_used_input.text()) if self.credit_used_input.text() else 0.0,
            'is_active': True
        }