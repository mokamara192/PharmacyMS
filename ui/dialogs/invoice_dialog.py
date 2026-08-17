from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QTableWidget, QTableWidgetItem, QTextEdit
)
from PySide6.QtCore import Qt


class InvoiceDialog(QDialog):
    """Invoice details dialog"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Invoice Details")
        self.setModal(True)
        self.resize(700, 500)
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Invoice header
        header_layout = QHBoxLayout()
        header_layout.addWidget(QLabel("Invoice Number:"))
        self.invoice_number_input = QLineEdit()
        self.invoice_number_input.setText("INV-20260515-00001")
        header_layout.addWidget(self.invoice_number_input)
        
        header_layout.addWidget(QLabel("Date:"))
        self.date_input = QLineEdit()
        self.date_input.setText("2026-05-15")
        header_layout.addWidget(self.date_input)
        
        layout.addLayout(header_layout)
        
        # Customer info
        customer_layout = QHBoxLayout()
        customer_layout.addWidget(QLabel("Customer:"))
        self.customer_input = QLineEdit()
        self.customer_input.setText("John Smith")
        customer_layout.addWidget(self.customer_input)
        
        customer_layout.addWidget(QLabel("Phone:"))
        self.phone_input = QLineEdit()
        self.phone_input.setText("555-0123")
        customer_layout.addWidget(self.phone_input)
        
        layout.addLayout(customer_layout)
        
        # Items table
        layout.addWidget(QLabel("Items:"))
        
        self.items_table = QTableWidget()
        self.items_table.setColumnCount(5)
        self.items_table.setHorizontalHeaderLabels([
            'Product', 'SKU', 'Quantity', 'Unit Price', 'Total'
        ])
        layout.addWidget(self.items_table)
        
        # Add sample items
        self.add_sample_items()
        
        # Totals
        totals_layout = QHBoxLayout()
        totals_layout.addWidget(QLabel("Subtotal:"))
        self.subtotal_input = QLineEdit()
        self.subtotal_input.setText("$45.50")
        totals_layout.addWidget(self.subtotal_input)
        
        totals_layout.addWidget(QLabel("Discount:"))
        self.discount_input = QLineEdit()
        self.discount_input.setText("$0.00")
        totals_layout.addWidget(self.discount_input)
        
        totals_layout.addWidget(QLabel("Tax:"))
        self.tax_input = QLineEdit()
        self.tax_input.setText("$4.55")
        totals_layout.addWidget(self.tax_input)
        
        totals_layout.addWidget(QLabel("Total:"))
        self.total_input = QLineEdit()
        self.total_input.setText("$50.05")
        totals_layout.addWidget(self.total_input)
        
        layout.addLayout(totals_layout)
        
        # Notes
        layout.addWidget(QLabel("Notes:"))
        self.notes_input = QTextEdit()
        self.notes_input.setPlaceholderText("Enter invoice notes...")
        layout.addWidget(self.notes_input)
        
        # Buttons
        button_layout = QHBoxLayout()
        self.print_btn = QPushButton("Print Invoice")
        self.email_btn = QPushButton("Email Invoice")
        self.cancel_btn = QPushButton("Close")
        
        button_layout.addWidget(self.print_btn)
        button_layout.addWidget(self.email_btn)
        button_layout.addWidget(self.cancel_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
        # Connect signals
        self.cancel_btn.clicked.connect(self.reject)
    
    def add_sample_items(self):
        """Add sample items to the table"""
        sample_items = [
            {'product': 'Amoxicillin 500mg', 'sku': 'AMX-500', 'quantity': 2, 'unit_price': 2.50},
            {'product': 'Paracetamol 500mg', 'sku': 'PAR-500', 'quantity': 5, 'unit_price': 1.00},
            {'product': 'Ibuprofen 200mg', 'sku': 'IBU-200', 'quantity': 3, 'unit_price': 0.75}
        ]
        
        self.items_table.setRowCount(len(sample_items))
        
        for row, item in enumerate(sample_items):
            self.items_table.setItem(row, 0, QTableWidgetItem(item['product']))
            self.items_table.setItem(row, 1, QTableWidgetItem(item['sku']))
            self.items_table.setItem(row, 2, QTableWidgetItem(str(item['quantity'])))
            self.items_table.setItem(row, 3, QTableWidgetItem(f"${item['unit_price']:.2f}"))
            self.items_table.setItem(row, 4, QTableWidgetItem(f"${item['quantity'] * item['unit_price']:.2f}"))
    
    def get_invoice_data(self):
        """Get invoice data from form"""
        return {
            'invoice_number': self.invoice_number_input.text(),
            'date': self.date_input.text(),
            'customer': self.customer_input.text(),
            'phone': self.phone_input.text(),
            'subtotal': float(self.subtotal_input.text().replace('$', '')),
            'discount': float(self.discount_input.text().replace('$', '')),
            'tax': float(self.tax_input.text().replace('$', '')),
            'total': float(self.total_input.text().replace('$', '')),
            'notes': self.notes_input.toPlainText()
        }