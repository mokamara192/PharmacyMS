from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QTableWidget, QTableWidgetItem, QLineEdit, QLabel,
    QMessageBox, QDialog, QComboBox, QDateEdit
)
from PySide6.QtCore import Qt, QDate
from business_logic.reports import ReportGenerator
from utils.logger import get_logger

logger = get_logger(__name__)


class ReportsModule(QWidget):
    """Reports module"""
    
    def __init__(self):
        super().__init__()
        self.report_generator = ReportGenerator()
        self.init_ui()
    
    def init_ui(self):
        """Initialize reports UI"""
        layout = QVBoxLayout()
        
        # Header
        header = QLabel("Reports & Analytics")
        header.setStyleSheet("font-size: 24px; font-weight: bold;")
        layout.addWidget(header)
        
        # Report selection
        report_layout = QHBoxLayout()
        report_layout.addWidget(QLabel("Report Type:"))
        
        self.report_combo = QComboBox()
        self.report_combo.addItems([
            "Sales Report",
            "Inventory Report",
            "Customer Report",
            "Prescription Report",
            "Financial Report"
        ])
        report_layout.addWidget(self.report_combo)
        
        layout.addLayout(report_layout)
        
        # Date range
        date_layout = QHBoxLayout()
        date_layout.addWidget(QLabel("From:"))
        
        self.from_date = QDateEdit()
        self.from_date.setDate(QDate.currentDate().addDays(-30))
        date_layout.addWidget(self.from_date)
        
        date_layout.addWidget(QLabel("To:"))
        
        self.to_date = QDateEdit()
        self.to_date.setDate(QDate.currentDate())
        date_layout.addWidget(self.to_date)
        
        layout.addLayout(date_layout)
        
        # Export options
        export_layout = QHBoxLayout()
        export_layout.addWidget(QLabel("Export Format:"))
        
        self.export_combo = QComboBox()
        self.export_combo.addItems(["PDF", "Excel", "CSV"])
        export_layout.addWidget(self.export_combo)
        
        generate_btn = QPushButton("Generate Report")
        generate_btn.clicked.connect(self.generate_report)
        export_layout.addWidget(generate_btn)
        
        layout.addLayout(export_layout)
        
        # Report preview
        preview_frame = QWidget()
        preview_layout = QVBoxLayout()
        
        preview_header = QLabel("Report Preview")
        preview_header.setStyleSheet("font-size: 16px; font-weight: bold;")
        preview_layout.addWidget(preview_header)
        
        self.preview_table = QTableWidget()
        self.preview_table.setColumnCount(5)
        self.preview_table.setHorizontalHeaderLabels([
            'Date', 'Invoice #', 'Customer', 'Total', 'Payment'
        ])
        preview_layout.addWidget(self.preview_table)
        
        preview_frame.setLayout(preview_layout)
        layout.addWidget(preview_frame)
        
        self.setLayout(layout)
    
    def generate_report(self):
        """Generate the selected report"""
        report_type = self.report_combo.currentText()
        from_date = self.from_date.date().toPython()
        to_date = self.to_date.date().toPython()
        export_format = self.export_combo.currentText()
        
        try:
            if report_type == "Sales Report":
                # In real implementation, this would generate the report
                # For now, just show sample data
                sample_data = [
                    {'date': '2026-05-15', 'invoice': 'INV-20260515-00001', 'customer': 'John Smith', 'total': 45.50, 'payment': 'Cash'},
                    {'date': '2026-05-15', 'invoice': 'INV-20260515-00002', 'customer': 'Jane Doe', 'total': 28.75, 'payment': 'Credit Card'},
                    {'date': '2026-05-14', 'invoice': 'INV-20260514-00001', 'customer': 'Robert Johnson', 'total': 62.30, 'payment': 'Cash'},
                ]
                
                self.preview_table.setRowCount(len(sample_data))
                for row, data in enumerate(sample_data):
                    self.preview_table.setItem(row, 0, QTableWidgetItem(data['date']))
                    self.preview_table.setItem(row, 1, QTableWidgetItem(data['invoice']))
                    self.preview_table.setItem(row, 2, QTableWidgetItem(data['customer']))
                    self.preview_table.setItem(row, 3, QTableWidgetItem(f"${data['total']:.2f}"))
                    self.preview_table.setItem(row, 4, QTableWidgetItem(data['payment']))
                
                QMessageBox.information(self, "Success", f"{report_type} generated successfully!")
            
        except Exception as e:
            logger.error(f"Error generating report: {e}")
            QMessageBox.critical(self, "Error", f"Error generating report: {e}")