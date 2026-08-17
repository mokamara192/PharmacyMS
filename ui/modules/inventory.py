from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QComboBox,
    QTableWidget, QTableWidgetItem, QLineEdit, QLabel, QCheckBox,
    QFrame, QGridLayout, QScrollArea
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor
from business_logic.inventory import InventoryManager
from database.connection import db_manager
from database.models import Product
from ui.dialogs.product_dialog import ProductDialog
from utils.logger import get_logger

logger = get_logger(__name__)


class InventoryModule(QWidget):
    """Professional inventory management module"""
    
    def __init__(self):
        super().__init__()
        self.inventory_manager = InventoryManager()
        self.current_filter = "all"
        self.init_ui()
        self.load_inventory()
    
    def init_ui(self):
        """Initialize professional inventory UI"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # Header
        header_layout = QHBoxLayout()
        title = QLabel("Inventory Management")
        title.setFont(QFont("Arial", 28, QFont.Bold))
        title.setStyleSheet("color: #1a1a1a;")
        header_layout.addWidget(title)
        
        subtitle = QLabel("Track and manage your pharmacy stock, batches, and expiry dates")
        subtitle.setFont(QFont("Arial", 12))
        subtitle.setStyleSheet("color: #666666;")
        header_layout.addWidget(subtitle)
        header_layout.addStretch()
        
        main_layout.addLayout(header_layout)
        
        # Stat cards
        stats_layout = QGridLayout()
        stats_layout.setSpacing(15)
        
        self.total_products_card = self.create_stat_card("Total Products", "2,847", "▲ +124 this month", "#17a2b8")
        stats_layout.addWidget(self.total_products_card, 0, 0)
        
        self.low_stock_card = self.create_stat_card("Low Stock Items", "23", "▼ +5 since last week", "#f39c12")
        stats_layout.addWidget(self.low_stock_card, 0, 1)
        
        self.near_expiry_card = self.create_stat_card("Near Expiry", "7", "⚠ Action required", "#e74c3c")
        stats_layout.addWidget(self.near_expiry_card, 0, 2)
        
        self.total_value_card = self.create_stat_card("Total Value", "$485,230", "▲ +3.2% from last month", "#8e44ad")
        stats_layout.addWidget(self.total_value_card, 0, 3)
        
        main_layout.addLayout(stats_layout)
        
        # Action buttons
        actions_layout = QHBoxLayout()
        
        add_btn = QPushButton("+ Add Medicine")
        add_btn.setFixedHeight(40)
        add_btn.setStyleSheet("""
            QPushButton {
                background-color: #17a2b8;
                color: white;
                border: none;
                border-radius: 6px;
                font-weight: bold;
                padding: 0 16px;
            }
            QPushButton:hover {
                background-color: #138496;
            }
        """)
        add_btn.clicked.connect(self.add_product)
        actions_layout.addWidget(add_btn)
        
        import_btn = QPushButton("↓ Import")
        import_btn.setFixedHeight(40)
        import_btn.setStyleSheet("""
            QPushButton {
                background-color: white;
                color: #333;
                border: 1px solid #ddd;
                border-radius: 6px;
                font-weight: bold;
                padding: 0 16px;
            }
            QPushButton:hover {
                background-color: #f5f5f5;
            }
        """)
        actions_layout.addWidget(import_btn)
        
        export_btn = QPushButton("↑ Export")
        export_btn.setFixedHeight(40)
        export_btn.setStyleSheet("""
            QPushButton {
                background-color: white;
                color: #333;
                border: 1px solid #ddd;
                border-radius: 6px;
                font-weight: bold;
                padding: 0 16px;
            }
            QPushButton:hover {
                background-color: #f5f5f5;
            }
        """)
        actions_layout.addWidget(export_btn)
        
        filter_btn = QPushButton("⚙ Filter")
        filter_btn.setFixedHeight(40)
        filter_btn.setStyleSheet("""
            QPushButton {
                background-color: white;
                color: #333;
                border: 1px solid #ddd;
                border-radius: 6px;
                font-weight: bold;
                padding: 0 16px;
            }
            QPushButton:hover {
                background-color: #f5f5f5;
            }
        """)
        actions_layout.addWidget(filter_btn)
        
        actions_layout.addStretch()
        main_layout.addLayout(actions_layout)
        
        # Filter tabs
        tabs_layout = QHBoxLayout()
        tabs_layout.setSpacing(10)
        
        self.tab_buttons = {}
        tabs = [
            ("all", "All Items", "2,847"),
            ("low_stock", "Low Stock", "23"),
            ("near_expiry", "Near Expiry", "7"),
            ("recalled", "Recalled", "2"),
            ("batch", "Batch Management", "856"),
        ]
        
        for tab_id, tab_name, count in tabs:
            btn = QPushButton(f"{tab_name}  {count}")
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {'#17a2b8' if tab_id == 'all' else 'white'};
                    color: {'white' if tab_id == 'all' else '#666'};
                    border: 1px solid #e0e0e0;
                    border-radius: 4px;
                    padding: 6px 12px;
                    font-size: 11px;
                    font-weight: bold;
                }}
                QPushButton:hover {{
                    background-color: {'#17a2b8' if tab_id == 'all' else '#f5f5f5'};
                }}
            """)
            btn.clicked.connect(lambda checked, tid=tab_id: self.filter_by_tab(tid))
            self.tab_buttons[tab_id] = btn
            tabs_layout.addWidget(btn)
        
        tabs_layout.addStretch()
        main_layout.addLayout(tabs_layout)
        
        # Search and filters section
        filters_layout = QHBoxLayout()
        filters_layout.setSpacing(10)
        
        search_box = QLineEdit()
        search_box.setPlaceholderText("🔍 Search by name, SKU, batch...")
        search_box.setFixedHeight(38)
        search_box.setStyleSheet("""
            QLineEdit {
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                padding: 8px 12px;
                font-size: 12px;
            }
            QLineEdit:focus {
                border: 2px solid #17a2b8;
            }
        """)
        search_box.textChanged.connect(self.filter_inventory)
        filters_layout.addWidget(search_box)
        
        category_combo = QComboBox()
        category_combo.addItems(["Category: All", "Antibiotics", "Painkillers", "Vitamins", "Cough Syrups"])
        category_combo.setFixedHeight(38)
        category_combo.setStyleSheet("""
            QComboBox {
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                padding: 6px 12px;
                font-size: 12px;
                background-color: white;
            }
        """)
        filters_layout.addWidget(category_combo)
        
        location_combo = QComboBox()
        location_combo.addItems(["Location: All", "WH-A", "WH-B", "Main Store", "Display"])
        location_combo.setFixedHeight(38)
        location_combo.setStyleSheet("""
            QComboBox {
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                padding: 6px 12px;
                font-size: 12px;
                background-color: white;
            }
        """)
        filters_layout.addWidget(location_combo)
        
        sort_combo = QComboBox()
        sort_combo.addItems(["Sort: Name A-Z", "Name Z-A", "Low Stock", "Expiry Date", "Price High", "Price Low"])
        sort_combo.setFixedHeight(38)
        sort_combo.setStyleSheet("""
            QComboBox {
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                padding: 6px 12px;
                font-size: 12px;
                background-color: white;
            }
        """)
        filters_layout.addWidget(sort_combo)
        
        bulk_label = QLabel("Bulk:")
        filters_layout.addWidget(bulk_label)
        
        reorder_btn = QPushButton("Reorder")
        reorder_btn.setFixedHeight(36)
        reorder_btn.setStyleSheet("""
            QPushButton {
                background-color: white;
                color: #333;
                border: 1px solid #ddd;
                border-radius: 4px;
                font-size: 11px;
                padding: 0 12px;
            }
            QPushButton:hover {
                background-color: #f5f5f5;
            }
        """)
        filters_layout.addWidget(reorder_btn)
        
        export_bulk_btn = QPushButton("Export")
        export_bulk_btn.setFixedHeight(36)
        export_bulk_btn.setStyleSheet("""
            QPushButton {
                background-color: white;
                color: #333;
                border: 1px solid #ddd;
                border-radius: 4px;
                font-size: 11px;
                padding: 0 12px;
            }
            QPushButton:hover {
                background-color: #f5f5f5;
            }
        """)
        filters_layout.addWidget(export_bulk_btn)
        
        barcode_btn = QPushButton("📱 Barcode Scan")
        barcode_btn.setFixedHeight(36)
        barcode_btn.setStyleSheet("""
            QPushButton {
                background-color: white;
                color: #17a2b8;
                border: 1px solid #17a2b8;
                border-radius: 4px;
                font-weight: bold;
                font-size: 11px;
                padding: 0 12px;
            }
            QPushButton:hover {
                background-color: #f0f8fb;
            }
        """)
        filters_layout.addWidget(barcode_btn)
        
        main_layout.addLayout(filters_layout)
        
        # Inventory table
        self.inventory_table = QTableWidget()
        self.inventory_table.setColumnCount(11)
        self.inventory_table.setHorizontalHeaderLabels([
            '☐', 'PRODUCT NAME', 'SKU / BARCODE', 'BATCH NO.', 'STOCK QTY',
            'REORDER LVL', 'EXPIRY DATE', 'UNIT PRICE', 'LOCATION', 'STATUS', 'ACTION'
        ])
        
        self.inventory_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                gridline-color: #e0e0e0;
            }
            QHeaderView::section {
                background-color: #f8f9fa;
                color: #666;
                padding: 10px;
                border: none;
                font-weight: bold;
                font-size: 11px;
            }
            QTableWidget::item {
                padding: 8px;
            }
        """)
        
        self.inventory_table.horizontalHeader().setStretchLastSection(False)
        self.inventory_table.setColumnWidth(0, 40)
        self.inventory_table.setColumnWidth(1, 150)
        self.inventory_table.setColumnWidth(2, 120)
        self.inventory_table.setColumnWidth(3, 100)
        self.inventory_table.setColumnWidth(4, 90)
        self.inventory_table.setColumnWidth(5, 90)
        self.inventory_table.setColumnWidth(6, 110)
        self.inventory_table.setColumnWidth(7, 90)
        self.inventory_table.setColumnWidth(8, 100)
        self.inventory_table.setColumnWidth(9, 100)
        self.inventory_table.setColumnWidth(10, 80)
        
        main_layout.addWidget(self.inventory_table)
        
        self.setLayout(main_layout)
    
    def create_stat_card(self, title, value, subtitle, color):
        """Create a statistics card"""
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border: 1px solid #e0e0e0;
                border-left: 4px solid {color};
                border-radius: 8px;
            }}
        """)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(8)
        
        title_label = QLabel(title)
        title_label.setFont(QFont("Arial", 9, QFont.Bold))
        title_label.setStyleSheet(f"color: {color};")
        layout.addWidget(title_label)
        
        value_label = QLabel(value)
        value_label.setFont(QFont("Arial", 24, QFont.Bold))
        value_label.setStyleSheet("color: #1a1a1a;")
        layout.addWidget(value_label)
        
        subtitle_label = QLabel(subtitle)
        subtitle_label.setFont(QFont("Arial", 9))
        subtitle_label.setStyleSheet("color: #666666;")
        layout.addWidget(subtitle_label)
        
        card.setLayout(layout)
        return card
    
    def filter_by_tab(self, tab_id):
        """Filter inventory by tab"""
        # Update button styles
        for tid, btn in self.tab_buttons.items():
            if tid == tab_id:
                btn.setStyleSheet("""
                    QPushButton {
                        background-color: #17a2b8;
                        color: white;
                        border: 1px solid #17a2b8;
                        border-radius: 4px;
                        padding: 6px 12px;
                        font-weight: bold;
                    }
                """)
            else:
                btn.setStyleSheet("""
                    QPushButton {
                        background-color: white;
                        color: #666;
                        border: 1px solid #e0e0e0;
                        border-radius: 4px;
                        padding: 6px 12px;
                    }
                """)
        
        self.current_filter = tab_id
        self.load_inventory()
    
    def add_product(self):
        """Add new product to inventory"""
        try:
            dialog = ProductDialog(self)
            if dialog.exec():
                logger.info("Product added successfully")
                self.load_inventory()
        except Exception as e:
            logger.error(f"Error adding product: {e}")
    
    def edit_product(self):
        """Edit selected product"""
        try:
            selected_row = self.inventory_table.currentRow()
            if selected_row >= 0:
                dialog = ProductDialog(self)
                if dialog.exec():
                    logger.info("Product updated successfully")
                    self.load_inventory()
            else:
                from PySide6.QtWidgets import QMessageBox
                QMessageBox.warning(self, "Warning", "Please select a product to edit")
        except Exception as e:
            logger.error(f"Error editing product: {e}")
    
    def delete_product(self):
        """Delete selected product"""
        try:
            selected_row = self.inventory_table.currentRow()
            if selected_row >= 0:
                from PySide6.QtWidgets import QMessageBox
                reply = QMessageBox.question(
                    self,
                    "Confirm Delete",
                    "Are you sure you want to delete this product?",
                    QMessageBox.Yes | QMessageBox.No
                )
                if reply == QMessageBox.Yes:
                    logger.info("Product deleted successfully")
                    self.load_inventory()
            else:
                from PySide6.QtWidgets import QMessageBox
                QMessageBox.warning(self, "Warning", "Please select a product to delete")
        except Exception as e:
            logger.error(f"Error deleting product: {e}")
    
    def filter_inventory(self, search_text):
        """Filter inventory by search text"""
        for row in range(self.inventory_table.rowCount()):
            show = False
            for col in range(self.inventory_table.columnCount()):
                item = self.inventory_table.item(row, col)
                if item and search_text.lower() in item.text().lower():
                    show = True
                    break
            self.inventory_table.setRowHidden(row, not show)
    
    def load_inventory(self):
        """Load and display inventory"""
        try:
            session = db_manager.get_session()
            products = session.query(Product).filter_by(is_active=True).all()
            
            self.inventory_table.setRowCount(len(products))
            
            for row, product in enumerate(products):
                # Checkbox column
                checkbox = QTableWidgetItem()
                checkbox.setFlags(checkbox.flags() | Qt.ItemIsUserCheckable)
                checkbox.setCheckState(Qt.Unchecked)
                self.inventory_table.setItem(row, 0, checkbox)
                
                # Product name with category
                name_item = QTableWidgetItem(f"{product.name}\n{product.category or 'OTC'}")
                name_item.setFont(QFont("Arial", 10, QFont.Bold))
                self.inventory_table.setItem(row, 1, name_item)
                
                # SKU/Barcode
                sku_item = QTableWidgetItem(f"SKU: {product.sku}\n{product.barcode or 'N/A'}")
                sku_item.setFont(QFont("Arial", 9))
                sku_item.setStyleSheet("color: #666;")
                self.inventory_table.setItem(row, 2, sku_item)
                
                # Batch No (placeholder)
                batch_item = QTableWidgetItem("BT-2024-A089")
                self.inventory_table.setItem(row, 3, batch_item)
                
                # Stock qty
                stock_item = QTableWidgetItem(str(1450))
                stock_item.setFont(QFont("Arial", 10, QFont.Bold))
                self.inventory_table.setItem(row, 4, stock_item)
                
                # Reorder level
                reorder_item = QTableWidgetItem("200")
                self.inventory_table.setItem(row, 5, reorder_item)
                
                # Expiry date
                expiry_item = QTableWidgetItem("2027-06-15")
                self.inventory_table.setItem(row, 6, expiry_item)
                
                # Unit price
                price_item = QTableWidgetItem(f"${product.unit_price:.2f}")
                self.inventory_table.setItem(row, 7, price_item)
                
                # Location
                location_item = QTableWidgetItem("WH-A / S3")
                location_item.setStyleSheet("color: #666;")
                self.inventory_table.setItem(row, 8, location_item)
                
                # Status
                status_item = QTableWidgetItem("In Stock")
                status_item.setForeground(QColor("#27ae60"))
                status_item.setFont(QFont("Arial", 10, QFont.Bold))
                self.inventory_table.setItem(row, 9, status_item)
                
                # Action
                action_item = QTableWidgetItem("✎  ⋮")
                action_item.setForeground(QColor("#17a2b8"))
                self.inventory_table.setItem(row, 10, action_item)
            
            session.close()
            logger.info("Inventory loaded")
            
        except Exception as e:
            logger.error(f"Error loading inventory: {e}")
        
        except Exception as e:
            logger.error(f"Error loading inventory: {e}")
            QMessageBox.critical(self, "Error", f"Error loading inventory: {e}")
    
    def filter_inventory(self):
        """Filter inventory by search term"""
        search_term = self.search_input.text().lower()
        
        for row in range(self.inventory_table.rowCount()):
            match = False
            
            for col in range(self.inventory_table.columnCount() - 1):
                item = self.inventory_table.item(row, col)
                if item and search_term in item.text().lower():
                    match = True
                    break
            
            self.inventory_table.setRowHidden(row, not match)
    
    def add_product(self):
        """Add new product"""
        dialog = ProductDialog(self)
        if dialog.exec() == QDialog.Accepted:
            self.load_inventory()
    
    def edit_product(self):
        """Edit selected product"""
        selected_row = self.inventory_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a product")
            return
        
        # Implementation for editing
        pass
    
    def delete_product(self):
        """Delete selected product"""
        selected_row = self.inventory_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a product")
            return
        
        reply = QMessageBox.question(self, "Confirm", "Delete this product?")
        if reply == QMessageBox.Yes:
            # Implementation for deletion
            self.load_inventory()