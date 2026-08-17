from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QComboBox, QTextEdit, QSpinBox, QCheckBox
)
from PySide6.QtCore import Qt


class ProductDialog(QDialog):
    """Add/Edit product dialog"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Product")
        self.setModal(True)
        self.resize(400, 500)
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Product Name
        layout.addWidget(QLabel("Product Name:"))
        self.name_input = QLineEdit()
        layout.addWidget(self.name_input)
        
        # SKU
        layout.addWidget(QLabel("SKU:"))
        self.sku_input = QLineEdit()
        layout.addWidget(self.sku_input)
        
        # Barcode
        layout.addWidget(QLabel("Barcode:"))
        self.barcode_input = QLineEdit()
        layout.addWidget(self.barcode_input)
        
        # Category
        layout.addWidget(QLabel("Category:"))
        self.category_combo = QComboBox()
        self.category_combo.addItems([
            "Antibiotics", "Painkillers", "Diabetes", "Hypertension",
            "Cardiovascular", "Respiratory", "Gastrointestinal",
            "Dermatological", "Vitamins", "Supplements"
        ])
        layout.addWidget(self.category_combo)
        
        # Manufacturer
        layout.addWidget(QLabel("Manufacturer:"))
        self.manufacturer_input = QLineEdit()
        layout.addWidget(self.manufacturer_input)
        
        # Unit Price
        price_layout = QHBoxLayout()
        price_layout.addWidget(QLabel("Unit Price:"))
        self.price_input = QLineEdit()
        price_layout.addWidget(self.price_input)
        layout.addLayout(price_layout)
        
        # Reorder Level
        reorder_layout = QHBoxLayout()
        reorder_layout.addWidget(QLabel("Reorder Level:"))
        self.reorder_input = QSpinBox()
        self.reorder_input.setRange(0, 1000)
        self.reorder_input.setValue(10)
        reorder_layout.addWidget(self.reorder_input)
        layout.addLayout(reorder_layout)
        
        # Description
        layout.addWidget(QLabel("Description:"))
        self.description_input = QTextEdit()
        self.description_input.setMaximumHeight(80)
        layout.addWidget(self.description_input)
        
        # Flags
        flags_layout = QHBoxLayout()
        self.requires_prescription = QCheckBox("Requires Prescription")
        self.is_controlled_substance = QCheckBox("Controlled Substance")
        flags_layout.addWidget(self.requires_prescription)
        flags_layout.addWidget(self.is_controlled_substance)
        layout.addLayout(flags_layout)
        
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
    
    def get_product_data(self):
        """Get product data from form"""
        return {
            'name': self.name_input.text(),
            'sku': self.sku_input.text(),
            'barcode': self.barcode_input.text(),
            'category': self.category_combo.currentText(),
            'manufacturer': self.manufacturer_input.text(),
            'unit_price': float(self.price_input.text()) if self.price_input.text() else 0.0,
            'reorder_level': self.reorder_input.value(),
            'description': self.description_input.toPlainText(),
            'requires_prescription': self.requires_prescription.isChecked(),
            'is_controlled_substance': self.is_controlled_substance.isChecked(),
            'is_active': True
        }