from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QTableWidget, QTableWidgetItem, QLineEdit, QLabel,
    QMessageBox, QDialog
)
from PySide6.QtCore import Qt
from utils.logger import get_logger

logger = get_logger(__name__)


class SuppliersModule(QWidget):
    """Supplier management module"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.load_suppliers()
    
    def init_ui(self):
        """Initialize suppliers UI"""
        layout = QVBoxLayout()
        
        # Toolbar
        toolbar_layout = QHBoxLayout()
        
        # Search
        toolbar_layout.addWidget(QLabel("Search:"))
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by name or contact...")
        self.search_input.textChanged.connect(self.filter_suppliers)
        toolbar_layout.addWidget(self.search_input)
        
        # Buttons
        add_btn = QPushButton("+ Add Supplier")
        add_btn.clicked.connect(self.add_supplier)
        toolbar_layout.addWidget(add_btn)
        
        edit_btn = QPushButton("Edit")
        edit_btn.clicked.connect(self.edit_supplier)
        toolbar_layout.addWidget(edit_btn)
        
        delete_btn = QPushButton("Delete")
        delete_btn.clicked.connect(self.delete_supplier)
        toolbar_layout.addWidget(delete_btn)
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_suppliers)
        toolbar_layout.addWidget(refresh_btn)
        
        layout.addLayout(toolbar_layout)
        
        # Suppliers table
        self.suppliers_table = QTableWidget()
        self.suppliers_table.setColumnCount(5)
        self.suppliers_table.setHorizontalHeaderLabels([
            'Name', 'Contact Person', 'Phone', 'Email', 'Rating'
        ])
        layout.addWidget(self.suppliers_table)
        
        self.setLayout(layout)
    
    def load_suppliers(self):
        """Load and display suppliers"""
        try:
            # In real implementation, this would query the database
            # For now, we'll use sample data
            sample_suppliers = [
                {'name': 'Pharma Inc', 'contact': 'John Smith', 'phone': '555-0123', 'email': 'contact@pharma.com', 'rating': '4.8'},
                {'name': 'Health Corp', 'contact': 'Jane Doe', 'phone': '555-0456', 'email': 'info@healthcorp.com', 'rating': '4.9'},
                {'name': 'MediSupply Ltd', 'contact': 'Robert Johnson', 'phone': '555-0789', 'email': 'sales@medisupply.com', 'rating': '4.7'},
            ]
            
            self.suppliers_table.setRowCount(len(sample_suppliers))
            
            for row, supplier in enumerate(sample_suppliers):
                self.suppliers_table.setItem(row, 0, QTableWidgetItem(supplier['name']))
                self.suppliers_table.setItem(row, 1, QTableWidgetItem(supplier['contact']))
                self.suppliers_table.setItem(row, 2, QTableWidgetItem(supplier['phone']))
                self.suppliers_table.setItem(row, 3, QTableWidgetItem(supplier['email']))
                self.suppliers_table.setItem(row, 4, QTableWidgetItem(supplier['rating']))
            
            logger.info("Suppliers loaded")
        
        except Exception as e:
            logger.error(f"Error loading suppliers: {e}")
            QMessageBox.critical(self, "Error", f"Error loading suppliers: {e}")
    
    def filter_suppliers(self):
        """Filter suppliers by search term"""
        search_term = self.search_input.text().lower()
        
        for row in range(self.suppliers_table.rowCount()):
            match = False
            
            for col in range(self.suppliers_table.columnCount() - 1):
                item = self.suppliers_table.item(row, col)
                if item and search_term in item.text().lower():
                    match = True
                    break
            
            self.suppliers_table.setRowHidden(row, not match)
    
    def add_supplier(self):
        """Add new supplier"""
        # Implementation for adding supplier
        pass
    
    def edit_supplier(self):
        """Edit selected supplier"""
        selected_row = self.suppliers_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a supplier")
            return
        
        # Implementation for editing
        pass
    
    def delete_supplier(self):
        """Delete selected supplier"""
        selected_row = self.suppliers_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a supplier")
            return
        
        reply = QMessageBox.question(self, "Confirm", "Delete this supplier?")
        if reply == QMessageBox.Yes:
            # Implementation for deletion
            self.load_suppliers()