from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QGridLayout, QTableWidget, QTableWidgetItem, QScrollArea
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor
from business_logic.inventory import InventoryManager
from business_logic.sales import SalesManager
from database.connection import db_manager
from database.models import Product, Invoice, AuditLog
from utils.logger import get_logger
from datetime import datetime, timedelta

logger = get_logger(__name__)


class DashboardModule(QWidget):
    """Professional admin dashboard"""
    
    def __init__(self):
        super().__init__()
        self.inventory_manager = InventoryManager()
        try:
            self.sales_manager = SalesManager()
        except:
            self.sales_manager = None
        self.init_ui()
        self.load_dashboard_data()
    
    def init_ui(self):
        """Initialize dashboard UI"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # Header
        header_layout = QHBoxLayout()
        title = QLabel("Dashboard")
        title.setFont(QFont("Arial", 28, QFont.Bold))
        title.setStyleSheet("color: #1a1a1a;")
        header_layout.addWidget(title)
        
        subheading = QLabel("Welcome back! Here's your pharmacy overview for today.")
        subheading.setFont(QFont("Arial", 12))
        subheading.setStyleSheet("color: #666666;")
        header_layout.addWidget(subheading)
        header_layout.addStretch()
        
        main_layout.addLayout(header_layout)
        
        # Key metrics cards
        metrics_layout = QGridLayout()
        metrics_layout.setSpacing(15)
        
        # Today's Sales
        self.sales_card = self.create_metric_card("TODAY'S SALES", "$12,486", "▲ 12.5% from yesterday", "#17a2b8")
        metrics_layout.addWidget(self.sales_card, 0, 0)
        
        # Total Prescriptions
        self.prescriptions_card = self.create_metric_card("TOTAL PRESCRIPTIONS", "148", "▲ 8.3% from yesterday", "#17a2b8")
        metrics_layout.addWidget(self.prescriptions_card, 0, 1)
        
        # Low Stock Items
        self.low_stock_card = self.create_metric_card("LOW STOCK ITEMS", "23", "▼ 5 new since yesterday", "#f39c12")
        metrics_layout.addWidget(self.low_stock_card, 0, 2)
        
        # Expiring Soon
        self.expiry_card = self.create_metric_card("EXPIRING SOON", "7", "Within 30 days", "#e74c3c")
        metrics_layout.addWidget(self.expiry_card, 0, 3)
        
        main_layout.addLayout(metrics_layout)
        
        # Content area - Revenue and Alerts
        content_layout = QHBoxLayout()
        content_layout.setSpacing(15)
        
        # Revenue Overview
        revenue_frame = QFrame()
        revenue_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #e0e0e0;
                border-radius: 8px;
            }
        """)
        revenue_layout = QVBoxLayout()
        revenue_layout.setContentsMargins(20, 20, 20, 20)
        
        revenue_title = QLabel("Revenue Overview")
        revenue_title.setFont(QFont("Arial", 14, QFont.Bold))
        revenue_layout.addWidget(revenue_title)
        
        revenue_subtitle = QLabel("Weekly sales performance")
        revenue_subtitle.setFont(QFont("Arial", 10))
        revenue_subtitle.setStyleSheet("color: #666666;")
        revenue_layout.addWidget(revenue_subtitle)
        
        # Simple bar chart placeholder
        chart_placeholder = QLabel("📊 Chart will display weekly revenue")
        chart_placeholder.setAlignment(Qt.AlignCenter)
        chart_placeholder.setStyleSheet("color: #999999; padding: 40px;")
        chart_placeholder.setFont(QFont("Arial", 11))
        revenue_layout.addWidget(chart_placeholder)
        
        view_report_btn = QPushButton("View Report →")
        view_report_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #17a2b8;
                border: none;
                font-weight: bold;
            }
            QPushButton:hover {
                text-decoration: underline;
            }
        """)
        revenue_layout.addWidget(view_report_btn)
        
        revenue_frame.setLayout(revenue_layout)
        content_layout.addWidget(revenue_frame)
        
        # Critical Alerts
        alerts_frame = QFrame()
        alerts_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #e0e0e0;
                border-radius: 8px;
            }
        """)
        alerts_layout = QVBoxLayout()
        alerts_layout.setContentsMargins(20, 20, 20, 20)
        
        alerts_title = QLabel("Critical Alerts")
        alerts_title.setFont(QFont("Arial", 14, QFont.Bold))
        alerts_layout.addWidget(alerts_title)
        
        alerts_subtitle = QLabel("Requires immediate attention")
        alerts_subtitle.setFont(QFont("Arial", 10))
        alerts_subtitle.setStyleSheet("color: #666666;")
        alerts_layout.addWidget(alerts_subtitle)
        
        # Alert items
        self.alerts_scroll = QScrollArea()
        self.alerts_scroll.setWidgetResizable(True)
        self.alerts_scroll.setStyleSheet("QScrollArea { border: none; }")
        
        alerts_content = QWidget()
        alerts_content_layout = QVBoxLayout()
        alerts_content_layout.setSpacing(10)
        
        self.alert_items = []
        alerts_content_layout.addStretch()
        
        alerts_content.setLayout(alerts_content_layout)
        self.alerts_scroll.setWidget(alerts_content)
        alerts_layout.addWidget(self.alerts_scroll)
        
        view_all_link = QPushButton("View All →")
        view_all_link.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #17a2b8;
                border: none;
                font-weight: bold;
            }
            QPushButton:hover {
                text-decoration: underline;
            }
        """)
        alerts_layout.addWidget(view_all_link)
        
        alerts_frame.setLayout(alerts_layout)
        content_layout.addWidget(alerts_frame)
        
        main_layout.addLayout(content_layout)
        
        # Bottom sections - Recent Sales and Top Medicines
        bottom_layout = QHBoxLayout()
        bottom_layout.setSpacing(15)
        
        # Recent Sales
        recent_frame = QFrame()
        recent_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #e0e0e0;
                border-radius: 8px;
            }
        """)
        recent_layout = QVBoxLayout()
        recent_layout.setContentsMargins(20, 20, 20, 20)
        
        recent_title = QLabel("Recent Sales")
        recent_title.setFont(QFont("Arial", 13, QFont.Bold))
        recent_layout.addWidget(recent_title)
        
        recent_subtitle = QLabel("Last 5 transactions")
        recent_subtitle.setFont(QFont("Arial", 9))
        recent_subtitle.setStyleSheet("color: #666666;")
        recent_layout.addWidget(recent_subtitle)
        
        self.sales_table = QTableWidget()
        self.sales_table.setColumnCount(4)
        self.sales_table.setHorizontalHeaderLabels(["INVOICE", "CUSTOMER", "AMOUNT", "STATUS"])
        self.sales_table.setStyleSheet("""
            QTableWidget {
                border: none;
                gridline-color: #e0e0e0;
            }
            QHeaderView::section {
                background-color: #f8f9fa;
                color: #666666;
                padding: 8px;
                font-weight: bold;
                font-size: 10px;
            }
        """)
        self.sales_table.horizontalHeader().setStretchLastSection(True)
        recent_layout.addWidget(self.sales_table)
        
        view_sales_link = QPushButton("View All →")
        view_sales_link.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #17a2b8;
                border: none;
                font-weight: bold;
            }
            QPushButton:hover {
                text-decoration: underline;
            }
        """)
        recent_layout.addWidget(view_sales_link)
        
        recent_frame.setLayout(recent_layout)
        bottom_layout.addWidget(recent_frame)
        
        # Top Selling Medicines
        medicines_frame = QFrame()
        medicines_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #e0e0e0;
                border-radius: 8px;
            }
        """)
        medicines_layout = QVBoxLayout()
        medicines_layout.setContentsMargins(20, 20, 20, 20)
        
        medicines_title = QLabel("Top Selling Medicines")
        medicines_title.setFont(QFont("Arial", 13, QFont.Bold))
        medicines_layout.addWidget(medicines_title)
        
        medicines_subtitle = QLabel("This month's best sellers")
        medicines_subtitle.setFont(QFont("Arial", 9))
        medicines_subtitle.setStyleSheet("color: #666666;")
        medicines_layout.addWidget(medicines_subtitle)
        
        self.medicines_table = QTableWidget()
        self.medicines_table.setColumnCount(3)
        self.medicines_table.setHorizontalHeaderLabels(["MEDICINE", "UNITS SOLD", "REVENUE"])
        self.medicines_table.setStyleSheet("""
            QTableWidget {
                border: none;
                gridline-color: #e0e0e0;
            }
            QHeaderView::section {
                background-color: #f8f9fa;
                color: #666666;
                padding: 8px;
                font-weight: bold;
                font-size: 10px;
            }
        """)
        self.medicines_table.horizontalHeader().setStretchLastSection(True)
        medicines_layout.addWidget(self.medicines_table)
        
        view_medicines_link = QPushButton("View Report →")
        view_medicines_link.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #17a2b8;
                border: none;
                font-weight: bold;
            }
            QPushButton:hover {
                text-decoration: underline;
            }
        """)
        medicines_layout.addWidget(view_medicines_link)
        
        medicines_frame.setLayout(medicines_layout)
        bottom_layout.addWidget(medicines_frame)
        
        main_layout.addLayout(bottom_layout)
        
        # Quick Actions
        actions_frame = QFrame()
        actions_frame.setStyleSheet("""
            QFrame {
                background-color: #f8f9fa;
                border: 1px solid #e0e0e0;
                border-radius: 8px;
            }
        """)
        actions_layout = QVBoxLayout()
        actions_layout.setContentsMargins(20, 15, 20, 15)
        
        actions_title = QLabel("Quick Actions")
        actions_title.setFont(QFont("Arial", 12, QFont.Bold))
        actions_layout.addWidget(actions_title)
        
        actions_buttons = QHBoxLayout()
        
        action_items = [
            "📊 New Sale",
            "➕ Add Medicine",
            "👤 Add Patient",
            "📋 Process Prescription",
            "⚙️ System Settings"
        ]
        
        for action in action_items:
            btn = QPushButton(action)
            btn.setFixedHeight(40)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: white;
                    color: #333333;
                    border: 1px solid #ddd;
                    border-radius: 6px;
                    font-size: 11px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #f0f0f0;
                }
            """)
            actions_buttons.addWidget(btn)
        
        actions_layout.addLayout(actions_buttons)
        actions_frame.setLayout(actions_layout)
        main_layout.addWidget(actions_frame)
        
        self.setLayout(main_layout)
    
    def create_metric_card(self, title, value, subtitle, color):
        """Create a metric card"""
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border: 1px solid #e0e0e0;
                border-radius: 8px;
                border-left: 4px solid {color};
            }}
        """)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(10)
        
        title_label = QLabel(title)
        title_label.setFont(QFont("Arial", 10, QFont.Bold))
        title_label.setStyleSheet(f"color: {color};")
        layout.addWidget(title_label)
        
        value_label = QLabel(value)
        value_label.setFont(QFont("Arial", 28, QFont.Bold))
        value_label.setStyleSheet("color: #1a1a1a;")
        layout.addWidget(value_label)
        
        subtitle_label = QLabel(subtitle)
        subtitle_label.setFont(QFont("Arial", 10))
        subtitle_label.setStyleSheet("color: #666666;")
        layout.addWidget(subtitle_label)
        
        card.setLayout(layout)
        return card
    
    def load_dashboard_data(self):
        """Load dashboard data from database"""
        try:
            session = db_manager.get_session()
            
            # Get low stock items
            low_stock = len(self.inventory_manager.get_low_stock_products())
            self.low_stock_card.findChild(QLabel, None).setText(str(low_stock))
            
            # Get expiring items
            expiry = len(self.inventory_manager.get_expiry_alerts())
            self.expiry_card.findChild(QLabel, None).setText(str(expiry))
            
            # Load sample data for tables
            self.load_sample_sales()
            self.load_sample_medicines()
            self.load_alerts()
            
            session.close()
        except Exception as e:
            logger.error(f"Error loading dashboard data: {e}")
    
    def load_sample_sales(self):
        """Load sample sales data"""
        try:
            sample_data = [
                ("#INV-001", "John Doe", "$150.00", "Completed"),
                ("#INV-002", "Jane Smith", "$75.50", "Completed"),
                ("#INV-003", "Robert Wilson", "$250.00", "Pending"),
                ("#INV-004", "Maria Garcia", "$120.00", "Completed"),
                ("#INV-005", "Ahmed Hassan", "$95.75", "Completed"),
            ]
            
            self.sales_table.setRowCount(len(sample_data))
            for row, (invoice, customer, amount, status) in enumerate(sample_data):
                self.sales_table.setItem(row, 0, QTableWidgetItem(invoice))
                self.sales_table.setItem(row, 1, QTableWidgetItem(customer))
                self.sales_table.setItem(row, 2, QTableWidgetItem(amount))
                
                status_item = QTableWidgetItem(status)
                if status == "Completed":
                    status_item.setForeground(QColor("#27ae60"))
                else:
                    status_item.setForeground(QColor("#f39c12"))
                self.sales_table.setItem(row, 3, status_item)
        except Exception as e:
            logger.error(f"Error loading sales data: {e}")
    
    def load_sample_medicines(self):
        """Load sample medicines data"""
        try:
            sample_data = [
                ("Paracetamol 500mg", "2,847", "$8,541"),
                ("Amoxicillin 500mg", "1,234", "$6,170"),
                ("Ibuprofen 200mg", "1,856", "$5,568"),
                ("Aspirin 100mg", "1,432", "$4,296"),
                ("Cough Syrup 100ml", "892", "$2,676"),
            ]
            
            self.medicines_table.setRowCount(len(sample_data))
            for row, (medicine, units, revenue) in enumerate(sample_data):
                self.medicines_table.setItem(row, 0, QTableWidgetItem(medicine))
                units_item = QTableWidgetItem(units)
                units_item.setForeground(QColor("#17a2b8"))
                self.medicines_table.setItem(row, 1, units_item)
                self.medicines_table.setItem(row, 2, QTableWidgetItem(revenue))
        except Exception as e:
            logger.error(f"Error loading medicines data: {e}")
    
    def load_alerts(self):
        """Load alerts"""
        try:
            alerts = [
                ("⚠️ Amoxicillin 500mg - Out of Stock", "Batch #AMB-2024-089 depleted", "3m ago"),
                ("🔴 Ibuprofen 200mg - Recalled", "FDA recall notice - Batch #IBU-2024-045", "15m ago"),
                ("⚠️ Paracetamol 500mg - Near Expiry", "47 units expire in 15 days", "1h ago"),
                ("💡 Cough Syrup 100ml - Low Stock", "Only 12 units remaining", "2h ago"),
                ("📋 5 Prescriptions Pending Review", "Dr. Smith's prescriptions need verification", "3h ago"),
            ]
            
            scroll_content = QWidget()
            scroll_layout = QVBoxLayout()
            scroll_layout.setSpacing(10)
            
            for alert_text, description, time in alerts[:3]:  # Show only 3 alerts
                alert_frame = QFrame()
                alert_frame.setStyleSheet("""
                    QFrame {
                        background-color: #f8f9fa;
                        border: 1px solid #e0e0e0;
                        border-radius: 6px;
                    }
                """)
                alert_layout = QVBoxLayout()
                alert_layout.setContentsMargins(12, 12, 12, 12)
                
                alert_title = QLabel(alert_text)
                alert_title.setFont(QFont("Arial", 10, QFont.Bold))
                alert_layout.addWidget(alert_title)
                
                alert_desc = QLabel(description)
                alert_desc.setFont(QFont("Arial", 9))
                alert_desc.setStyleSheet("color: #666666;")
                alert_layout.addWidget(alert_desc)
                
                alert_time = QLabel(time)
                alert_time.setFont(QFont("Arial", 8))
                alert_time.setStyleSheet("color: #999999;")
                alert_layout.addWidget(alert_time)
                
                alert_frame.setLayout(alert_layout)
                scroll_layout.addWidget(alert_frame)
            
            scroll_layout.addStretch()
            scroll_content.setLayout(scroll_layout)
            
            # Replace the scroll area content
            self.alerts_scroll.setWidget(scroll_content)
        except Exception as e:
            logger.error(f"Error loading alerts: {e}")
        
        except Exception as e:
            logger.error(f"Error loading dashboard data: {e}")
            self.alerts_list.setText(f"Error loading data: {e}")