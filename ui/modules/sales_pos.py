from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QTableWidget, QTableWidgetItem, QLineEdit, QLabel,
    QMessageBox, QComboBox, QFrame, QHeaderView
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from business_logic.sales import SalesManager
from utils.logger import get_logger

logger = get_logger(__name__)


class SalesPosModule(QWidget):
    """Professional Sales/POS module"""
    
    def __init__(self):
        super().__init__()
        self.sales_manager = SalesManager()
        self.init_ui()
    
    def init_ui(self):
        """Initialize POS UI with professional styling"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        
        # Header
        header_layout = QHBoxLayout()
        header = QLabel("Point of Sale (POS)")
        header_font = QFont("Arial", 24)
        header_font.setBold(True)
        header.setFont(header_font)
        header_layout.addWidget(header)
        header_layout.addStretch()
        main_layout.addLayout(header_layout)
        
        # Sales metrics
        metrics_layout = QHBoxLayout()
        metrics_layout.setSpacing(10)
        self.today_sales_card = self.create_metric_card("Today's Sales", "$4,250.00", "12 transactions", "#17a2b8")
        self.pending_orders_card = self.create_metric_card("Pending Orders", "5", "Awaiting payment", "#f39c12")
        self.total_discount_card = self.create_metric_card("Total Discount", "$125.50", "Today", "#e67e22")
        self.transactions_card = self.create_metric_card("Transactions", "156", "This month", "#27ae60")
        
        metrics_layout.addWidget(self.today_sales_card)
        metrics_layout.addWidget(self.pending_orders_card)
        metrics_layout.addWidget(self.total_discount_card)
        metrics_layout.addWidget(self.transactions_card)
        main_layout.addLayout(metrics_layout)
        
        # Content area
        content_layout = QHBoxLayout()
        content_layout.setSpacing(15)
        
        # Left side - Product search and selection
        left_layout = QVBoxLayout()
        
        # Search section
        search_frame = QFrame()
        search_frame.setStyleSheet("QFrame { background-color: #ffffff; border: 1px solid #e0e0e0; border-radius: 6px; padding: 15px; }")
        search_layout = QVBoxLayout(search_frame)
        
        search_label = QLabel("Search & Add Products")
        search_label_font = QFont("Arial", 12)
        search_label_font.setBold(True)
        search_label.setFont(search_label_font)
        search_layout.addWidget(search_label)
        
        # Search input
        search_input_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Search by product name or SKU...")
        self.search_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                font-size: 11px;
                background-color: #f8f9fa;
            }
            QLineEdit:focus {
                border: 2px solid #17a2b8;
                background-color: #ffffff;
            }
        """)
        self.search_input.textChanged.connect(self.search_products)
        search_input_layout.addWidget(self.search_input)
        search_layout.addLayout(search_input_layout)
        
        # Category filter
        category_layout = QHBoxLayout()
        category_layout.addWidget(QLabel("Category:"))
        self.category_combo = QComboBox()
        self.category_combo.addItems(["All", "Antibiotics", "Painkillers", "Vitamins", "Cough Syrups", "Supplements"])
        self.category_combo.setStyleSheet("""
            QComboBox {
                padding: 8px;
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                background-color: #f8f9fa;
                font-size: 11px;
            }
        """)
        category_layout.addWidget(self.category_combo)
        category_layout.addStretch()
        search_layout.addLayout(category_layout)
        
        left_layout.addWidget(search_frame)
        
        # Customer selection
        customer_frame = QFrame()
        customer_frame.setStyleSheet("QFrame { background-color: #ffffff; border: 1px solid #e0e0e0; border-radius: 6px; padding: 15px; }")
        customer_layout = QVBoxLayout(customer_frame)
        
        customer_label = QLabel("Customer Information")
        customer_label_font = QFont("Arial", 12)
        customer_label_font.setBold(True)
        customer_label.setFont(customer_label_font)
        customer_layout.addWidget(customer_label)
        
        combo_layout = QHBoxLayout()
        combo_layout.addWidget(QLabel("Customer:"))
        self.customer_combo = QComboBox()
        self.customer_combo.addItems(["Walk-in Customer", "John Smith (ID: 123)", "Jane Doe (ID: 456)", "Robert Johnson (ID: 789)"])
        self.customer_combo.setStyleSheet("""
            QComboBox {
                padding: 8px;
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                background-color: #f8f9fa;
                font-size: 11px;
                min-width: 200px;
            }
        """)
        combo_layout.addWidget(self.customer_combo)
        combo_layout.addStretch()
        customer_layout.addLayout(combo_layout)
        
        left_layout.addWidget(customer_frame)
        left_layout.addStretch()
        
        # Right side - Shopping cart
        right_layout = QVBoxLayout()
        
        cart_frame = QFrame()
        cart_frame.setStyleSheet("QFrame { background-color: #ffffff; border: 1px solid #e0e0e0; border-radius: 6px; padding: 15px; }")
        cart_layout = QVBoxLayout(cart_frame)
        
        cart_label = QLabel("Shopping Cart")
        cart_label_font = QFont("Arial", 12)
        cart_label_font.setBold(True)
        cart_label.setFont(cart_label_font)
        cart_layout.addWidget(cart_label)
        
        # Cart table
        self.cart_table = QTableWidget()
        self.cart_table.setColumnCount(6)
        self.cart_table.setHorizontalHeaderLabels(['Product', 'SKU', 'Qty', 'Unit Price', 'Discount', 'Total'])
        self.cart_table.horizontalHeader().setStyleSheet("""
            QHeaderView::section {
                background-color: #f8f9fa;
                padding: 10px;
                border: none;
                border-right: 1px solid #e0e0e0;
                font-weight: bold;
                font-size: 10px;
            }
        """)
        self.cart_table.setColumnWidth(0, 120)
        self.cart_table.setColumnWidth(1, 80)
        self.cart_table.setColumnWidth(2, 50)
        self.cart_table.setColumnWidth(3, 90)
        self.cart_table.setColumnWidth(4, 80)
        self.cart_table.setColumnWidth(5, 90)
        self.cart_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #e0e0e0;
                gridline-color: #e0e0e0;
            }
            QTableWidget::item {
                padding: 5px;
                border-bottom: 1px solid #f0f0f0;
            }
        """)
        cart_layout.addWidget(self.cart_table)
        
        # Cart totals
        totals_frame = QFrame()
        totals_frame.setStyleSheet("QFrame { background-color: #f8f9fa; border: 1px solid #e0e0e0; border-radius: 6px; padding: 12px; margin-top: 10px; }")
        totals_layout = QVBoxLayout(totals_frame)
        
        # Subtotal
        subtotal_row = QHBoxLayout()
        subtotal_row.addWidget(QLabel("Subtotal:"))
        self.subtotal_label = QLabel("$0.00")
        self.subtotal_label.setStyleSheet("font-weight: bold;")
        subtotal_row.addStretch()
        subtotal_row.addWidget(self.subtotal_label)
        totals_layout.addLayout(subtotal_row)
        
        # Tax
        tax_row = QHBoxLayout()
        tax_row.addWidget(QLabel("Tax (10%):"))
        self.tax_label = QLabel("$0.00")
        self.tax_label.setStyleSheet("font-weight: bold;")
        tax_row.addStretch()
        tax_row.addWidget(self.tax_label)
        totals_layout.addLayout(tax_row)
        
        # Total
        total_row = QHBoxLayout()
        total_label = QLabel("Total:")
        total_label.setStyleSheet("font-weight: bold; font-size: 12px;")
        total_row.addWidget(total_label)
        self.total_label = QLabel("$0.00")
        total_label_font = QFont("Arial", 14)
        total_label_font.setBold(True)
        self.total_label.setFont(total_label_font)
        self.total_label.setStyleSheet("color: #17a2b8; font-weight: bold;")
        total_row.addStretch()
        total_row.addWidget(self.total_label)
        totals_layout.addLayout(total_row)
        
        cart_layout.addWidget(totals_frame)
        
        right_layout.addWidget(cart_frame)
        
        # Payment section
        payment_frame = QFrame()
        payment_frame.setStyleSheet("QFrame { background-color: #ffffff; border: 1px solid #e0e0e0; border-radius: 6px; padding: 15px; }")
        payment_layout = QVBoxLayout(payment_frame)
        
        payment_label = QLabel("Payment Information")
        payment_label_font = QFont("Arial", 12)
        payment_label_font.setBold(True)
        payment_label.setFont(payment_label_font)
        payment_layout.addWidget(payment_label)
        
        method_layout = QHBoxLayout()
        method_layout.addWidget(QLabel("Payment Method:"))
        self.payment_combo = QComboBox()
        self.payment_combo.addItems(["Cash", "Credit Card", "Debit Card", "Check", "Mobile Payment"])
        self.payment_combo.setStyleSheet("""
            QComboBox {
                padding: 8px;
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                background-color: #f8f9fa;
                font-size: 11px;
            }
        """)
        method_layout.addWidget(self.payment_combo)
        method_layout.addStretch()
        payment_layout.addLayout(method_layout)
        
        # Action buttons
        action_layout = QHBoxLayout()
        action_layout.setSpacing(10)
        
        clear_cart_btn = QPushButton("Clear Cart")
        clear_cart_btn.setStyleSheet("""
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
        clear_cart_btn.clicked.connect(self.clear_cart)
        action_layout.addWidget(clear_cart_btn)
        
        process_btn = QPushButton("Process Sale")
        process_btn.setStyleSheet("""
            QPushButton {
                background-color: #17a2b8;
                color: white;
                border: none;
                padding: 12px 30px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #138496;
            }
        """)
        process_btn.clicked.connect(self.process_sale)
        action_layout.addWidget(process_btn)
        
        payment_layout.addLayout(action_layout)
        
        right_layout.addWidget(payment_frame)
        
        content_layout.addLayout(left_layout, 1)
        content_layout.addLayout(right_layout, 1)
        
        main_layout.addLayout(content_layout)
        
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
    
    def search_products(self):
        """Search for products"""
        search_term = self.search_input.text().strip()
        if not search_term:
            return
        logger.info(f"Searching for products: {search_term}")
    
    def add_to_cart(self, product_name, sku, quantity, unit_price, discount=0):
        """Add item to shopping cart"""
        row = self.cart_table.rowCount()
        self.cart_table.setRowCount(row + 1)
        
        total = (unit_price * quantity) - discount
        
        self.cart_table.setItem(row, 0, QTableWidgetItem(product_name))
        self.cart_table.setItem(row, 1, QTableWidgetItem(sku))
        self.cart_table.setItem(row, 2, QTableWidgetItem(str(quantity)))
        self.cart_table.setItem(row, 3, QTableWidgetItem(f"${unit_price:.2f}"))
        self.cart_table.setItem(row, 4, QTableWidgetItem(f"${discount:.2f}"))
        self.cart_table.setItem(row, 5, QTableWidgetItem(f"${total:.2f}"))
        
        self.update_totals()
    
    def update_totals(self):
        """Update cart totals"""
        subtotal = 0
        for row in range(self.cart_table.rowCount()):
            total_item = self.cart_table.item(row, 5)
            if total_item:
                subtotal += float(total_item.text().replace('$', ''))
        
        tax = subtotal * 0.10
        total = subtotal + tax
        
        self.subtotal_label.setText(f"${subtotal:.2f}")
        self.tax_label.setText(f"${tax:.2f}")
        self.total_label.setText(f"${total:.2f}")
    
    def clear_cart(self):
        """Clear shopping cart"""
        self.cart_table.setRowCount(0)
        self.subtotal_label.setText("$0.00")
        self.tax_label.setText("$0.00")
        self.total_label.setText("$0.00")
    
    def process_sale(self):
        """Process the sale"""
        if self.cart_table.rowCount() == 0:
            QMessageBox.warning(self, "Warning", "Cart is empty. Add products to proceed.")
            return
        
        total_amount = self.total_label.text()
        payment_method = self.payment_combo.currentText()
        customer = self.customer_combo.currentText()
        
        QMessageBox.information(self, "Success", f"Sale processed successfully!\n\nTotal: {total_amount}\nPayment: {payment_method}\nCustomer: {customer}")
        
        self.clear_cart()