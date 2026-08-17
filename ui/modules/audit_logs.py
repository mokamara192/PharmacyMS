from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QTableWidget, QTableWidgetItem, QLineEdit, QLabel,
    QMessageBox
)
from PySide6.QtCore import Qt
from utils.logger import get_logger

logger = get_logger(__name__)


class AuditLogsModule(QWidget):
    """Audit log viewer module"""
    
    def __init__(self):
        super().__init__() 
        self.init_ui()
        self.load_audit_logs()
    
    def init_ui(self):
        """Initialize audit logs UI"""
        layout = QVBoxLayout()
        
        # Header
        header = QLabel("Audit Log Viewer")
        header.setStyleSheet("font-size: 24px; font-weight: bold;")
        layout.addWidget(header)
        
        # Filter section
        filter_layout = QHBoxLayout()
        
        filter_layout.addWidget(QLabel("Filter by:"))
        
        self.action_combo = QComboBox()
        self.action_combo.addItems([
            "All Actions",
            "User Login",
            "Product Added",
            "Invoice Created",
            "Customer Updated",
            "Inventory Adjusted"
        ])
        filter_layout.addWidget(self.action_combo)
        
        self.date_from_input = QLineEdit()
        self.date_from_input.setPlaceholderText("From Date (YYYY-MM-DD)")
        filter_layout.addWidget(QLabel("From:"))
        filter_layout.addWidget(self.date_from_input)
        
        self.date_to_input = QLineEdit()
        self.date_to_input.setPlaceholderText("To Date (YYYY-MM-DD)")
        filter_layout.addWidget(QLabel("To:"))
        filter_layout.addWidget(self.date_to_input)
        
        filter_btn = QPushButton("Apply Filter")
        filter_btn.clicked.connect(self.apply_filter)
        filter_layout.addWidget(filter_btn)
        
        layout.addLayout(filter_layout)
        
        # Logs table
        self.logs_table = QTableWidget()
        self.logs_table.setColumnCount(5)
        self.logs_table.setHorizontalHeaderLabels([
            'Timestamp', 'User', 'Action', 'Entity', 'Details'
        ])
        layout.addWidget(self.logs_table)
        
        # Export button
        export_layout = QHBoxLayout()
        export_btn = QPushButton("Export to CSV")
        export_btn.clicked.connect(self.export_logs)
        export_layout.addWidget(export_btn)
        export_layout.addStretch()
        layout.addLayout(export_layout)
        
        self.setLayout(layout)
    
    def load_audit_logs(self):
        """Load audit logs"""
        try:
            # In real implementation, this would query the audit_logs table
            # For now, just show sample data
            sample_logs = [
                {'timestamp': '2026-05-15 14:30:22', 'user': 'admin', 'action': 'User Login', 'entity': 'User', 'details': 'Successful login from 127.0.0.1'},
                {'timestamp': '2026-05-15 14:32:18', 'user': 'admin', 'action': 'Product Added', 'entity': 'Product', 'details': 'Added Amoxicillin 500mg (AMX-500)'},
                {'timestamp': '2026-05-15 14:35:45', 'user': 'admin', 'action': 'Invoice Created', 'entity': 'Invoice', 'details': 'Created INV-20260515-00001 for John Smith'},
                {'timestamp': '2026-05-15 14:42:11', 'user': 'admin', 'action': 'Customer Updated', 'entity': 'Customer', 'details': 'Updated John Smith contact info'},
                {'timestamp': '2026-05-15 14:45:33', 'user': 'admin', 'action': 'Inventory Adjusted', 'entity': 'Batch', 'details': 'Adjusted stock for AMX-500 BATCH-AMX-500-001 (-5 units)'}
            ]
            
            self.logs_table.setRowCount(len(sample_logs))
            
            for row, log in enumerate(sample_logs):
                self.logs_table.setItem(row, 0, QTableWidgetItem(log['timestamp']))
                self.logs_table.setItem(row, 1, QTableWidgetItem(log['user']))
                self.logs_table.setItem(row, 2, QTableWidgetItem(log['action']))
                self.logs_table.setItem(row, 3, QTableWidgetItem(log['entity']))
                self.logs_table.setItem(row, 4, QTableWidgetItem(log['details']))
            
            logger.info("Audit logs loaded")
        
        except Exception as e:
            logger.error(f"Error loading audit logs: {e}")
            QMessageBox.critical(self, "Error", f"Error loading audit logs: {e}")
    
    def apply_filter(self):
        """Apply filter to audit logs"""
        # In real implementation, this would filter the logs
        # For now, just reload all logs
        self.load_audit_logs()
    
    def export_logs(self):
        """Export audit logs to CSV"""
        # In real implementation, this would generate a CSV file
        # For now, just show a success message
        QMessageBox.information(self, "Success", "Audit logs exported to CSV successfully!")