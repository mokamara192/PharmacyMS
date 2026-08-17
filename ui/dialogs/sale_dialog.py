from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QComboBox, QTableWidget, QTableWidgetItem
)
from PySide6.QtCore import Qt


class SaleDialog(QDialog):
    """Process sale dialog"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Process Sale")
        self.setModal(True)
        self.resize(600, 400)
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Customer selection
        customer_layout = QHBoxLayout()
        customer_layout.addWidget(QLabel("Customer:"))
        self.customer_combo = QComboBox()
        self.customer_combo.addItems([
            "Walk-in Customer",
            "John Smith (ID: 123)",
            "Jane Doe (ID: 456)",
            "Robert Johnson (ID: 789)"
        ])
        customer_layout.addWidget(self.customer_combo)
        layout.addLayout(customer_layout)
        
        # Products table
        layout.addWidget(QLabel("Products:"))
        
        self.products_table = QTableWidget()
        self.products_table.setColumnCount(4)
        self.products_table.setHorizontalHeaderLabels([
            'Product', 'SKU', 'Quantity', 'Unit Price'
        ])
        layout.addWidget(self.products_table)
        
        # Add product row
        add_layout = QHBoxLayout()
        add_layout.addWidget(QLabel("Add Product:"))
        
        self.product_combo = QComboBox()
        self.product_combo.addItems([
            "Amoxicillin 500mg",
            "Paracetamol 500mg",
            "Ibuprofen 200mg",
            "Metformin 500mg"
        ])
        add_layout.addWidget(self.product_combo)
        
        self.quantity_input = QLineEdit()
        self.quantity_input.setText("1")
        add_layout.addWidget(QLabel("Qty:"))
        add_layout.addWidget(self.quantity_input)
        
        add_btn = QPushButton("Add to Cart")
        add_btn.clicked.connect(self.add_to_cart)
        add_layout.addWidget(add_btn)
        
        layout.addLayout(add_layout)
        
        # Payment section
        payment_layout = QHBoxLayout()
        payment_layout.addWidget(QLabel("Payment Method:"))
        
        self.payment_combo = QComboBox()
        self.payment_combo.addItems(["Cash", "Credit Card", "Debit Card", "Check"])
        payment_layout.addWidget(self.payment_combo)
        
        self.amount_input = QLineEdit()
        self.amount_input.setText("0.00")
        payment_layout.addWidget(QLabel("Amount:"))
        payment_layout.addWidget(self.amount_input)
        
        layout.addLayout(payment_layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        self.process_btn = QPushButton("Process Sale")
        self.cancel_btn = QPushButton("Cancel")
        button_layout.addWidget(self.process_btn)
        button_layout.addWidget(self.cancel_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
        # Connect signals
        self.process_btn.clicked.connect(self.accept)
        self.cancel_btn.clicked.connect(self.reject)
    
    def add_to_cart(self):
        """Add product to cart"""
        product_name = self.product_combo.currentText()
        sku = "SKU-001"  # In real implementation, this would come from database
        quantity = int(self.quantity_input.text()) if self.quantity_input.text().isdigit() else 1
        unit_price = 10.0  # In real implementation, this would come from database
        
        row = self.products_table.rowCount()
        self.products_table.setRowCount(row + 1)
        
        self.products_table.setItem(row, 0, QTableWidgetItem(product_name))
        self.products_table.setItem(row, 1, QTableWidgetItem(sku))
        self.products_table.setItem(row, 2, QTableWidgetItem(str(quantity)))
        self.products_table.setItem(row, 3, QTableWidgetItem(f"${unit_price:.2f}"))
    
    def get_sale_data(self):
        """Get sale data from form"""
        return {
            'customer_id': self.customer_combo.currentIndex(),
            'items': [],
            'payment_method': self.payment_combo.currentText(),
            'amount': float(self.amount_input.text()) if self.amount_input.text() else 0.0
        }