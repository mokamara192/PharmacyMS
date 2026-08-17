from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QTableWidget, QTableWidgetItem, QLineEdit, QLabel,
    QMessageBox, QComboBox, QFrame, QHeaderView
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from business_logic.customers import CustomerManager
from utils.logger import get_logger

logger = get_logger(__name__)


class CustomersModule(QWidget):
    """Professional customer management module"""
    
    def __init__(self):
        super().__init__()
        self.customer_manager = CustomerManager()
        self.init_ui()
        self.load_customers()
    
    def init_ui(self):
        """Initialize customers UI with professional styling"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        
        # Header
        header_layout = QHBoxLayout()
        header = QLabel("Patient Management")
        header_font = QFont("Arial", 24)
        header_font.setBold(True)
        header.setFont(header_font)
        header_layout.addWidget(header)
        header_layout.addStretch()
        main_layout.addLayout(header_layout)
        
        # Metrics
        metrics_layout = QHBoxLayout()
        metrics_layout.setSpacing(10)
        self.total_customers_card = self.create_metric_card("Total Patients", "1,248", "Active records", "#17a2b8")
        self.new_this_month_card = self.create_metric_card("New This Month", "47", "New registrations", "#27ae60")
        self.total_spent_card = self.create_metric_card("Total Spending", "$125,430", "All time", "#9b59b6")
        self.avg_transaction_card = self.create_metric_card("Avg. Transaction", "$185.50", "Per patient", "#e67e22")
        
        metrics_layout.addWidget(self.total_customers_card)
        metrics_layout.addWidget(self.new_this_month_card)
        metrics_layout.addWidget(self.total_spent_card)
        metrics_layout.addWidget(self.avg_transaction_card)
        main_layout.addLayout(metrics_layout)
        
        # Toolbar
        toolbar_frame = QFrame()
        toolbar_frame.setStyleSheet("QFrame { background-color: #ffffff; border: 1px solid #e0e0e0; border-radius: 6px; padding: 15px; }")
        toolbar_layout = QVBoxLayout(toolbar_frame)
        
        # Search and filters
        search_filter_layout = QHBoxLayout()
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Search by name, phone, email, or patient ID...")
        self.search_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                font-size: 11px;
                background-color: #f8f9fa;
                min-width: 350px;
            }
            QLineEdit:focus {
                border: 2px solid #17a2b8;
                background-color: #ffffff;
            }
        """)
        self.search_input.textChanged.connect(self.filter_customers)
        search_filter_layout.addWidget(self.search_input)
        
        # Segment filter
        search_filter_layout.addWidget(QLabel("Segment:"))
        self.segment_combo = QComboBox()
        self.segment_combo.addItems(["All", "VIP", "Regular", "Occasional", "Inactive"])
        self.segment_combo.setStyleSheet("""
            QComboBox {
                padding: 8px;
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                background-color: #f8f9fa;
                font-size: 11px;
                min-width: 120px;
            }
        """)
        search_filter_layout.addWidget(self.segment_combo)
        
        # Sort filter
        search_filter_layout.addWidget(QLabel("Sort:"))
        self.sort_combo = QComboBox()
        self.sort_combo.addItems(["Name A-Z", "Name Z-A", "Spending High-Low", "Spending Low-High", "Recent Activity", "Join Date"])
        self.sort_combo.setStyleSheet("""
            QComboBox {
                padding: 8px;
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                background-color: #f8f9fa;
                font-size: 11px;
                min-width: 140px;
            }
        """)
        search_filter_layout.addWidget(self.sort_combo)
        
        search_filter_layout.addStretch()
        toolbar_layout.addLayout(search_filter_layout)
        
        # Action buttons
        action_layout = QHBoxLayout()
        
        add_btn = QPushButton("+ Add Patient")
        add_btn.setStyleSheet("""
            QPushButton {
                background-color: #17a2b8;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #138496;
            }
        """)
        add_btn.clicked.connect(self.add_customer)
        action_layout.addWidget(add_btn)
        
        edit_btn = QPushButton("✎ Edit")
        edit_btn.setStyleSheet("""
            QPushButton {
                background-color: #ffffff;
                color: #666666;
                border: 1px solid #e0e0e0;
                padding: 10px 20px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #f8f9fa;
                border: 1px solid #17a2b8;
            }
        """)
        edit_btn.clicked.connect(self.edit_customer)
        action_layout.addWidget(edit_btn)
        
        view_btn = QPushButton("👁 View Details")
        view_btn.setStyleSheet("""
            QPushButton {
                background-color: #ffffff;
                color: #666666;
                border: 1px solid #e0e0e0;
                padding: 10px 20px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #f8f9fa;
            }
        """)
        action_layout.addWidget(view_btn)
        
        delete_btn = QPushButton("🗑 Delete")
        delete_btn.setStyleSheet("""
            QPushButton {
                background-color: #ffffff;
                color: #e74c3c;
                border: 1px solid #e74c3c;
                padding: 10px 20px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #ffe6e6;
            }
        """)
        delete_btn.clicked.connect(self.delete_customer)
        action_layout.addWidget(delete_btn)
        
        export_btn = QPushButton("⬇ Export")
        export_btn.setStyleSheet("""
            QPushButton {
                background-color: #ffffff;
                color: #666666;
                border: 1px solid #e0e0e0;
                padding: 10px 20px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #f8f9fa;
            }
        """)
        action_layout.addWidget(export_btn)
        
        action_layout.addStretch()
        
        refresh_btn = QPushButton("↻ Refresh")
        refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #ffffff;
                color: #666666;
                border: 1px solid #e0e0e0;
                padding: 10px 20px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #f8f9fa;
            }
        """)
        refresh_btn.clicked.connect(self.load_customers)
        action_layout.addWidget(refresh_btn)
        
        toolbar_layout.addLayout(action_layout)
        main_layout.addWidget(toolbar_frame)
        
        # Customers table
        self.customers_table = QTableWidget()
        self.customers_table.setColumnCount(7)
        self.customers_table.setHorizontalHeaderLabels([
            'Patient ID', 'Name', 'Phone', 'Email', 'Purchases', 'Total Spent', 'Status'
        ])
        self.customers_table.horizontalHeader().setStyleSheet("""
            QHeaderView::section {
                background-color: #f8f9fa;
                padding: 10px;
                border: none;
                border-right: 1px solid #e0e0e0;
                font-weight: bold;
                font-size: 10px;
            }
        """)
        self.customers_table.setColumnWidth(0, 100)
        self.customers_table.setColumnWidth(1, 140)
        self.customers_table.setColumnWidth(2, 120)
        self.customers_table.setColumnWidth(3, 160)
        self.customers_table.setColumnWidth(4, 90)
        self.customers_table.setColumnWidth(5, 110)
        self.customers_table.setColumnWidth(6, 90)
        self.customers_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #e0e0e0;
                gridline-color: #e0e0e0;
            }
            QTableWidget::item {
                padding: 8px;
                border-bottom: 1px solid #f0f0f0;
            }
        """)
        
        main_layout.addWidget(self.customers_table)
        
        self.setLayout(main_layout)
    
    def create_metric_card(self, title, value, subtitle, color):
        """Create a styled metric card"""
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: #ffffff;
                border: 1px solid #e0e0e0;
                border-left: 4px solid {color};
                border-radius: 6px;
                padding: 15px;
            }}
        """)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(5)
        
        title_label = QLabel(title)
        title_label.setStyleSheet("color: #666666; font-size: 11px; font-weight: bold;")
        layout.addWidget(title_label)
        
        value_label = QLabel(value)
        value_font = QFont("Arial", 18)
        value_font.setBold(True)
        value_label.setFont(value_font)
        value_label.setStyleSheet("color: #000000;")
        layout.addWidget(value_label)
        
        subtitle_label = QLabel(subtitle)
        subtitle_label.setStyleSheet("color: #999999; font-size: 10px;")
        layout.addWidget(subtitle_label)
        
        return card
    
    def load_customers(self):
        """Load and display customers"""
        try:
            sample_customers = [
                {'id': 'P-001', 'name': 'John Smith', 'phone': '555-0123', 'email': 'john@example.com', 'purchases': 12, 'spent': 2450.50, 'status': 'VIP'},
                {'id': 'P-002', 'name': 'Jane Doe', 'phone': '555-0456', 'email': 'jane@example.com', 'purchases': 8, 'spent': 1189.75, 'status': 'Regular'},
                {'id': 'P-003', 'name': 'Robert Johnson', 'phone': '555-0789', 'email': 'robert@example.com', 'purchases': 15, 'spent': 3210.20, 'status': 'VIP'},
                {'id': 'P-004', 'name': 'Maria Garcia', 'phone': '555-9012', 'email': 'maria@example.com', 'purchases': 3, 'spent': 425.00, 'status': 'Occasional'},
                {'id': 'P-005', 'name': 'David Wilson', 'phone': '555-3456', 'email': 'david@example.com', 'purchases': 1, 'spent': 89.50, 'status': 'Inactive'},
            ]
            
            self.customers_table.setRowCount(len(sample_customers))
            
            for row, customer in enumerate(sample_customers):
                self.customers_table.setItem(row, 0, QTableWidgetItem(customer['id']))
                self.customers_table.setItem(row, 1, QTableWidgetItem(customer['name']))
                self.customers_table.setItem(row, 2, QTableWidgetItem(customer['phone']))
                self.customers_table.setItem(row, 3, QTableWidgetItem(customer['email']))
                self.customers_table.setItem(row, 4, QTableWidgetItem(str(customer['purchases'])))
                self.customers_table.setItem(row, 5, QTableWidgetItem(f"${customer['spent']:.2f}"))
                
                status_item = QTableWidgetItem(customer['status'])
                if customer['status'] == 'VIP':
                    status_item.setStyleSheet("background-color: #e8d4f8; color: #6f1d77;")
                elif customer['status'] == 'Regular':
                    status_item.setStyleSheet("background-color: #d4edda; color: #155724;")
                elif customer['status'] == 'Occasional':
                    status_item.setStyleSheet("background-color: #fff3cd; color: #856404;")
                elif customer['status'] == 'Inactive':
                    status_item.setStyleSheet("background-color: #e2e3e5; color: #383d41;")
                self.customers_table.setItem(row, 6, status_item)
            
            logger.info("Customers loaded")
        
        except Exception as e:
            logger.error(f"Error loading customers: {e}")
            QMessageBox.critical(self, "Error", f"Error loading customers: {e}")
    
    def filter_customers(self):
        """Filter customers by search term"""
        search_term = self.search_input.text().lower()
        
        for row in range(self.customers_table.rowCount()):
            match = False
            
            for col in range(self.customers_table.columnCount() - 1):
                item = self.customers_table.item(row, col)
                if item and search_term in item.text().lower():
                    match = True
                    break
            
            self.customers_table.setRowHidden(row, not match)
    
    def add_customer(self):
        """Add new customer"""
        QMessageBox.information(self, "Add Patient", "This feature will open a patient registration dialog.")
    
    def edit_customer(self):
        """Edit selected customer"""
        selected_row = self.customers_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a patient to edit")
            return
        
        customer_name = self.customers_table.item(selected_row, 1).text()
        QMessageBox.information(self, "Edit Patient", f"Edit patient: {customer_name}")
    
    def delete_customer(self):
        """Delete selected customer"""
        selected_row = self.customers_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a patient to delete")
            return
        
        reply = QMessageBox.question(self, "Confirm Delete", "Are you sure you want to delete this patient record?")
        if reply == QMessageBox.Yes:
            self.customers_table.removeRow(selected_row)
            logger.info("Customer deleted")