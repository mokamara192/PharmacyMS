from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QTableWidget, QTableWidgetItem, QLineEdit, QLabel,
    QMessageBox, QComboBox, QFrame, QHeaderView
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from utils.logger import get_logger

logger = get_logger(__name__)


class PrescriptionsModule(QWidget):
    """Professional prescription management module"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.load_prescriptions()
    
    def init_ui(self):
        """Initialize prescriptions UI with professional styling"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        
        # Header
        header_layout = QHBoxLayout()
        header = QLabel("Prescription Management")
        header_font = QFont("Arial", 24)
        header_font.setBold(True)
        header.setFont(header_font)
        header_layout.addWidget(header)
        header_layout.addStretch()
        main_layout.addLayout(header_layout)
        
        # Metrics
        metrics_layout = QHBoxLayout()
        metrics_layout.setSpacing(10)
        self.total_prescriptions_card = self.create_metric_card("Total Prescriptions", "324", "Active records", "#17a2b8")
        self.pending_card = self.create_metric_card("Pending", "12", "Awaiting review", "#f39c12")
        self.filled_card = self.create_metric_card("Filled", "289", "Completed", "#27ae60")
        self.expired_card = self.create_metric_card("Expired", "23", "Needs renewal", "#e74c3c")
        
        metrics_layout.addWidget(self.total_prescriptions_card)
        metrics_layout.addWidget(self.pending_card)
        metrics_layout.addWidget(self.filled_card)
        metrics_layout.addWidget(self.expired_card)
        main_layout.addLayout(metrics_layout)
        
        # Toolbar
        toolbar_frame = QFrame()
        toolbar_frame.setStyleSheet("QFrame { background-color: #ffffff; border: 1px solid #e0e0e0; border-radius: 6px; padding: 15px; }")
        toolbar_layout = QVBoxLayout(toolbar_frame)
        
        # Search and filters
        search_filter_layout = QHBoxLayout()
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Search by patient name, prescription #, or doctor...")
        self.search_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                font-size: 11px;
                background-color: #f8f9fa;
                min-width: 300px;
            }
            QLineEdit:focus {
                border: 2px solid #17a2b8;
                background-color: #ffffff;
            }
        """)
        self.search_input.textChanged.connect(self.filter_prescriptions)
        search_filter_layout.addWidget(self.search_input)
        
        # Status filter
        search_filter_layout.addWidget(QLabel("Status:"))
        self.status_combo = QComboBox()
        self.status_combo.addItems(["All", "Pending", "Filled", "Expired", "Archived"])
        self.status_combo.setStyleSheet("""
            QComboBox {
                padding: 8px;
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                background-color: #f8f9fa;
                font-size: 11px;
                min-width: 120px;
            }
        """)
        self.status_combo.currentTextChanged.connect(self.filter_by_status)
        search_filter_layout.addWidget(self.status_combo)
        
        # Date range filter
        search_filter_layout.addWidget(QLabel("Date:"))
        self.date_combo = QComboBox()
        self.date_combo.addItems(["All", "Today", "This Week", "This Month", "This Year"])
        self.date_combo.setStyleSheet("""
            QComboBox {
                padding: 8px;
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                background-color: #f8f9fa;
                font-size: 11px;
                min-width: 120px;
            }
        """)
        search_filter_layout.addWidget(self.date_combo)
        
        search_filter_layout.addStretch()
        toolbar_layout.addLayout(search_filter_layout)
        
        # Action buttons
        action_layout = QHBoxLayout()
        
        add_btn = QPushButton("+ Add Prescription")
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
        add_btn.clicked.connect(self.add_prescription)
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
        edit_btn.clicked.connect(self.edit_prescription)
        action_layout.addWidget(edit_btn)
        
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
        delete_btn.clicked.connect(self.delete_prescription)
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
        refresh_btn.clicked.connect(self.load_prescriptions)
        action_layout.addWidget(refresh_btn)
        
        toolbar_layout.addLayout(action_layout)
        main_layout.addWidget(toolbar_frame)
        
        # Prescriptions table
        self.prescriptions_table = QTableWidget()
        self.prescriptions_table.setColumnCount(8)
        self.prescriptions_table.setHorizontalHeaderLabels([
            'Prescription #', 'Patient', 'Doctor', 'Issue Date', 'Expiry Date', 'Status', 'Items', 'Action'
        ])
        self.prescriptions_table.horizontalHeader().setStyleSheet("""
            QHeaderView::section {
                background-color: #f8f9fa;
                padding: 10px;
                border: none;
                border-right: 1px solid #e0e0e0;
                font-weight: bold;
                font-size: 10px;
            }
        """)
        self.prescriptions_table.setColumnWidth(0, 110)
        self.prescriptions_table.setColumnWidth(1, 130)
        self.prescriptions_table.setColumnWidth(2, 120)
        self.prescriptions_table.setColumnWidth(3, 110)
        self.prescriptions_table.setColumnWidth(4, 110)
        self.prescriptions_table.setColumnWidth(5, 100)
        self.prescriptions_table.setColumnWidth(6, 80)
        self.prescriptions_table.setColumnWidth(7, 80)
        self.prescriptions_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #e0e0e0;
                gridline-color: #e0e0e0;
            }
            QTableWidget::item {
                padding: 8px;
                border-bottom: 1px solid #f0f0f0;
            }
        """)
        
        main_layout.addWidget(self.prescriptions_table)
        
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
    
    def load_prescriptions(self):
        """Load and display prescriptions"""
        try:
            sample_prescriptions = [
                {'number': 'RX-2026-001', 'patient': 'John Smith', 'doctor': 'Dr. Sarah Chen', 'issue': '2026-05-10', 'expiry': '2026-08-10', 'status': 'Filled', 'items': '3'},
                {'number': 'RX-2026-002', 'patient': 'Jane Doe', 'doctor': 'Dr. Michael Johnson', 'issue': '2026-05-12', 'expiry': '2026-08-12', 'status': 'Filled', 'items': '2'},
                {'number': 'RX-2026-003', 'patient': 'Robert Johnson', 'doctor': 'Dr. Emily Williams', 'issue': '2026-05-14', 'expiry': '2026-05-14', 'status': 'Expired', 'items': '5'},
                {'number': 'RX-2026-004', 'patient': 'Maria Garcia', 'doctor': 'Dr. James Brown', 'issue': '2026-06-10', 'expiry': '2026-09-10', 'status': 'Pending', 'items': '1'},
                {'number': 'RX-2026-005', 'patient': 'David Wilson', 'doctor': 'Dr. Sarah Chen', 'issue': '2026-06-11', 'expiry': '2026-09-11', 'status': 'Filled', 'items': '4'},
            ]
            
            self.prescriptions_table.setRowCount(len(sample_prescriptions))
            
            for row, rx in enumerate(sample_prescriptions):
                self.prescriptions_table.setItem(row, 0, QTableWidgetItem(rx['number']))
                self.prescriptions_table.setItem(row, 1, QTableWidgetItem(rx['patient']))
                self.prescriptions_table.setItem(row, 2, QTableWidgetItem(rx['doctor']))
                self.prescriptions_table.setItem(row, 3, QTableWidgetItem(rx['issue']))
                self.prescriptions_table.setItem(row, 4, QTableWidgetItem(rx['expiry']))
                
                status_item = QTableWidgetItem(rx['status'])
                if rx['status'] == 'Filled':
                    status_item.setStyleSheet("background-color: #d4edda; color: #155724;")
                elif rx['status'] == 'Expired':
                    status_item.setStyleSheet("background-color: #f8d7da; color: #721c24;")
                elif rx['status'] == 'Pending':
                    status_item.setStyleSheet("background-color: #fff3cd; color: #856404;")
                self.prescriptions_table.setItem(row, 5, status_item)
                
                self.prescriptions_table.setItem(row, 6, QTableWidgetItem(rx['items']))
                self.prescriptions_table.setItem(row, 7, QTableWidgetItem("View"))
            
            logger.info("Prescriptions loaded")
        
        except Exception as e:
            logger.error(f"Error loading prescriptions: {e}")
            QMessageBox.critical(self, "Error", f"Error loading prescriptions: {e}")
    
    def filter_prescriptions(self):
        """Filter prescriptions by search term"""
        search_term = self.search_input.text().lower()
        
        for row in range(self.prescriptions_table.rowCount()):
            match = False
            
            for col in range(self.prescriptions_table.columnCount() - 1):
                item = self.prescriptions_table.item(row, col)
                if item and search_term in item.text().lower():
                    match = True
                    break
            
            self.prescriptions_table.setRowHidden(row, not match)
    
    def filter_by_status(self):
        """Filter prescriptions by status"""
        status = self.status_combo.currentText()
        
        for row in range(self.prescriptions_table.rowCount()):
            if status == "All":
                self.prescriptions_table.setRowHidden(row, False)
            else:
                status_item = self.prescriptions_table.item(row, 5)
                if status_item and status_item.text() != status:
                    self.prescriptions_table.setRowHidden(row, True)
                else:
                    self.prescriptions_table.setRowHidden(row, False)
    
    def add_prescription(self):
        """Add new prescription"""
        QMessageBox.information(self, "Add Prescription", "This feature will open a prescription creation dialog.")
    
    def edit_prescription(self):
        """Edit selected prescription"""
        selected_row = self.prescriptions_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a prescription to edit")
            return
        
        rx_number = self.prescriptions_table.item(selected_row, 0).text()
        QMessageBox.information(self, "Edit Prescription", f"Edit prescription {rx_number}")
    
    def delete_prescription(self):
        """Delete selected prescription"""
        selected_row = self.prescriptions_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a prescription to delete")
            return
        
        reply = QMessageBox.question(self, "Confirm Delete", "Are you sure you want to delete this prescription?")
        if reply == QMessageBox.Yes:
            self.prescriptions_table.removeRow(selected_row)
            logger.info("Prescription deleted")