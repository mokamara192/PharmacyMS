from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QComboBox, QTextEdit, QSpinBox
)
from PySide6.QtCore import Qt


class PrescriptionDialog(QDialog):
    """Add/Edit prescription dialog"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Prescription")
        self.setModal(True)
        self.resize(600, 500)
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Patient info
        patient_layout = QHBoxLayout()
        patient_layout.addWidget(QLabel("Patient:"))
        self.patient_combo = QComboBox()
        self.patient_combo.addItems([
            "John Smith (ID: 123)",
            "Jane Doe (ID: 456)",
            "Robert Johnson (ID: 789)"
        ])
        patient_layout.addWidget(self.patient_combo)
        layout.addLayout(patient_layout)
        
        # Doctor info
        doctor_layout = QHBoxLayout()
        doctor_layout.addWidget(QLabel("Doctor Name:"))
        self.doctor_input = QLineEdit()
        doctor_layout.addWidget(self.doctor_input)
        
        doctor_layout.addWidget(QLabel("License:"))
        self.license_input = QLineEdit()
        doctor_layout.addWidget(self.license_input)
        layout.addLayout(doctor_layout)
        
        # Prescription details
        details_layout = QVBoxLayout()
        details_layout.addWidget(QLabel("Prescription Details"))
        
        # Prescription number
        number_layout = QHBoxLayout()
        number_layout.addWidget(QLabel("Prescription Number:"))
        self.number_input = QLineEdit()
        self.number_input.setText("RX-2026-001")
        number_layout.addWidget(self.number_input)
        details_layout.addLayout(number_layout)
        
        # Date and expiry
        date_layout = QHBoxLayout()
        date_layout.addWidget(QLabel("Prescription Date:"))
        self.date_input = QLineEdit()
        self.date_input.setText("2026-05-15")
        date_layout.addWidget(self.date_input)
        
        date_layout.addWidget(QLabel("Expiry Date:"))
        self.expiry_input = QLineEdit()
        self.expiry_input.setText("2026-08-15")
        date_layout.addWidget(self.expiry_input)
        details_layout.addLayout(date_layout)
        
        # Diagnosis and instructions
        diagnosis_layout = QHBoxLayout()
        diagnosis_layout.addWidget(QLabel("Diagnosis:"))
        self.diagnosis_input = QLineEdit()
        diagnosis_layout.addWidget(self.diagnosis_input)
        details_layout.addLayout(diagnosis_layout)
        
        instructions_layout = QHBoxLayout()
        instructions_layout.addWidget(QLabel("Special Instructions:"))
        self.instructions_input = QLineEdit()
        instructions_layout.addWidget(self.instructions_input)
        details_layout.addLayout(instructions_layout)
        
        # Refill information
        refill_layout = QHBoxLayout()
        refill_layout.addWidget(QLabel("Refillable:"))
        self.refill_checkbox = QCheckBox()
        refill_layout.addWidget(self.refill_checkbox)
        
        refill_layout.addWidget(QLabel("Refills Remaining:"))
        self.refills_input = QSpinBox()
        self.refills_input.setRange(0, 10)
        self.refills_input.setValue(3)
        refill_layout.addWidget(self.refills_input)
        details_layout.addLayout(refill_layout)
        
        layout.addLayout(details_layout)
        
        # Items section
        items_layout = QVBoxLayout()
        items_layout.addWidget(QLabel("Prescription Items"))
        
        # Add item row
        add_item_layout = QHBoxLayout()
        add_item_layout.addWidget(QLabel("Product:"))
        
        self.product_combo = QComboBox()
        self.product_combo.addItems([
            "Amoxicillin 500mg",
            "Paracetamol 500mg",
            "Ibuprofen 200mg",
            "Metformin 500mg"
        ])
        add_item_layout.addWidget(self.product_combo)
        
        add_item_layout.addWidget(QLabel("Quantity:"))
        self.quantity_input = QSpinBox()
        self.quantity_input.setRange(1, 100)
        self.quantity_input.setValue(30)
        add_item_layout.addWidget(self.quantity_input)
        
        add_item_layout.addWidget(QLabel("Dosage:"))
        self.dosage_input = QLineEdit()
        self.dosage_input.setText("500mg twice daily")
        add_item_layout.addWidget(self.dosage_input)
        
        add_item_layout.addWidget(QLabel("Duration:"))
        self.duration_input = QLineEdit()
        self.duration_input.setText("7 days")
        add_item_layout.addWidget(self.duration_input)
        
        add_btn = QPushButton("Add Item")
        add_btn.clicked.connect(self.add_item)
        add_item_layout.addWidget(add_btn)
        
        items_layout.addLayout(add_item_layout)
        
        # Items table
        self.items_table = QTableWidget()
        self.items_table.setColumnCount(5)
        self.items_table.setHorizontalHeaderLabels([
            'Product', 'Quantity', 'Dosage', 'Duration', 'Special Instructions'
        ])
        items_layout.addWidget(self.items_table)
        
        layout.addLayout(items_layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        self.save_btn = QPushButton("Save Prescription")
        self.cancel_btn = QPushButton("Cancel")
        button_layout.addWidget(self.save_btn)
        button_layout.addWidget(self.cancel_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
        # Connect signals
        self.save_btn.clicked.connect(self.accept)
        self.cancel_btn.clicked.connect(self.reject)
    
    def add_item(self):
        """Add prescription item to table"""
        product = self.product_combo.currentText()
        quantity = self.quantity_input.value()
        dosage = self.dosage_input.text()
        duration = self.duration_input.text()
        instructions = ""
        
        row = self.items_table.rowCount()
        self.items_table.setRowCount(row + 1)
        
        self.items_table.setItem(row, 0, QTableWidgetItem(product))
        self.items_table.setItem(row, 1, QTableWidgetItem(str(quantity)))
        self.items_table.setItem(row, 2, QTableWidgetItem(dosage))
        self.items_table.setItem(row, 3, QTableWidgetItem(duration))
        self.items_table.setItem(row, 4, QTableWidgetItem(instructions))
    
    def get_prescription_data(self):
        """Get prescription data from form"""
        return {
            'prescription_number': self.number_input.text(),
            'patient_id': self.patient_combo.currentIndex() + 1,
            'doctor_name': self.doctor_input.text(),
            'doctor_license': self.license_input.text(),
            'prescription_date': self.date_input.text(),
            'expiry_date': self.expiry_input.text(),
            'diagnosis': self.diagnosis_input.text(),
            'special_instructions': self.instructions_input.text(),
            'is_refillable': self.refill_checkbox.isChecked(),
            'refills_remaining': self.refills_input.value(),
            'items': []
        }