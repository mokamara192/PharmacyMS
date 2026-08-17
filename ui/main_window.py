from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QStackedWidget, QPushButton, QLabel, QLineEdit,
    QApplication, QFrame, QScrollArea
)
from PySide6.QtCore import Qt, QDateTime, QTimer, QSize
from PySide6.QtGui import QIcon, QFont, QColor
from datetime import datetime
from utils.logger import get_logger
from config import APP_NAME
import sys

# Import modules
from ui.modules.dashboard import DashboardModule
from ui.modules.inventory import InventoryModule
from ui.modules.sales_pos import SalesPosModule
from ui.modules.customers import CustomersModule
from ui.modules.prescriptions import PrescriptionsModule
from ui.modules.suppliers import SuppliersModule
from ui.modules.reports import ReportsModule
from ui.modules.settings import SettingsModule
from ui.modules.audit_logs import AuditLogsModule

logger = get_logger(__name__)


class MainWindow(QMainWindow):
    """Main application window with professional UI"""
    
    def __init__(self):
        super().__init__() 
        self.current_user = None
        self.setWindowTitle(APP_NAME)
        self.setGeometry(0, 0, 1600, 900)
        
        # Initialize UI
        self.init_ui()
        self.apply_styles()
        
        # Start update timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_clock)
        self.timer.start(1000)
        
        logger.info("Main window initialized")
    
    def init_ui(self):
        """Initialize user interface"""
        # Create main widget
        main_widget = QWidget()
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Create sidebar
        self.sidebar = self.create_sidebar()
        main_layout.addWidget(self.sidebar)
        
        # Create main content area
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)
        
        # Create header
        self.header = self.create_header()
        content_layout.addWidget(self.header)
        
        # Create stacked widget for pages
        self.pages = QStackedWidget()
        content_layout.addWidget(self.pages, 1)
        
        # Create content widget
        content_widget = QWidget()
        content_widget.setLayout(content_layout)
        main_layout.addWidget(content_widget, 1)
        
        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)
    
    def create_header(self):
        """Create top header with search and user info"""
        header_widget = QWidget()
        header_widget.setStyleSheet("""
            QWidget {
                background-color: #ffffff;
                border-bottom: 1px solid #e0e0e0;
            }
        """)
        layout = QHBoxLayout()
        layout.setContentsMargins(20, 15, 20, 15)
        layout.setSpacing(20)
        
        # Search box
        search_box = QLineEdit()
        search_box.setPlaceholderText("Search medicines, patients, prescriptions...")
        search_box.setFixedHeight(40)
        search_box.setStyleSheet("""
            QLineEdit {
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                padding: 8px 12px;
                font-size: 12px;
                background-color: #f8f9fa;
            }
            QLineEdit:focus {
                border: 2px solid #17a2b8;
                background-color: #ffffff;
            }
        """)
        layout.addWidget(search_box)
        
        layout.addStretch()
        
        # Notifications icon
        notif_btn = QPushButton("🔔")
        notif_btn.setFixedSize(40, 40)
        notif_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
                font-size: 20px;
            }
            QPushButton:hover {
                background-color: #f0f0f0;
                border-radius: 6px;
            }
        """)
        layout.addWidget(notif_btn)
        
        # Messages icon
        msg_btn = QPushButton("💬")
        msg_btn.setFixedSize(40, 40)
        msg_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
                font-size: 20px;
            }
            QPushButton:hover {
                background-color: #f0f0f0;
                border-radius: 6px;
            }
        """)
        layout.addWidget(msg_btn)
        
        # Date/Time
        self.datetime_label = QLabel()
        self.datetime_label.setStyleSheet("color: #666666; font-size: 12px;")
        self.datetime_label.setMinimumWidth(180)
        layout.addWidget(self.datetime_label)
        
        # User menu
        self.user_btn = QPushButton()
        self.user_btn.setFixedHeight(40)
        self.user_btn.setCursor(Qt.PointingHandCursor)
        self.user_btn.setStyleSheet("""
            QPushButton {
                background-color: #e8f4f8;
                border: 1px solid #17a2b8;
                border-radius: 6px;
                padding: 8px 12px;
                color: #17a2b8;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #d0e8f0;
            }
        """)
        self.user_btn.clicked.connect(self.show_user_menu)
        layout.addWidget(self.user_btn)
        
        header_widget.setLayout(layout)
        return header_widget
    
    def create_sidebar(self):
        """Create professional navigation sidebar"""
        sidebar_widget = QWidget()
        sidebar_widget.setFixedWidth(222)
        sidebar_widget.setStyleSheet("""
            QWidget {
                background-color: #0d1f2d;
            }
        """)
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Branding
        branding = QWidget()
        branding.setStyleSheet("background-color: #0d1f2d;")
        branding_layout = QHBoxLayout()
        branding_layout.setContentsMargins(15, 15, 15, 15)
        
        logo_circle = QLabel("☙")
        logo_circle.setFont(QFont("Arial", 24))
        logo_circle.setStyleSheet("color: #17a2b8;")
        branding_layout.addWidget(logo_circle)
        
        brand_text = QLabel("PharmaCare Pro")
        brand_text.setFont(QFont("Arial", 12, QFont.Bold))
        brand_text.setStyleSheet("color: white; margin-left: 8px;")
        branding_layout.addWidget(brand_text)
        branding_layout.addStretch()
        
        branding.setLayout(branding_layout)
        layout.addWidget(branding)
        
        # Separator
        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setStyleSheet("background-color: #1a3a52;")
        layout.addWidget(sep)
        
        # MAIN section
        main_label = QLabel("MAIN")
        main_label.setStyleSheet("color: #7a8f9f; font-size: 10px; font-weight: bold; padding: 15px 15px 8px;")
        layout.addWidget(main_label)
        
        main_items = [
            ("📊 Dashboard", self.show_dashboard),
        ]
        
        for label, callback in main_items:
            btn = self.create_nav_button(label, callback)
            layout.addWidget(btn)
        
        # OPERATIONS section
        ops_label = QLabel("OPERATIONS")
        ops_label.setStyleSheet("color: #7a8f9f; font-size: 10px; font-weight: bold; padding: 15px 15px 8px;")
        layout.addWidget(ops_label)
        
        ops_items = [
            ("📦 Inventory", self.show_inventory),
            ("💰 Sales & Billing", self.show_sales),
            ("💊 Prescriptions", self.show_prescriptions),
        ]
        
        for label, callback in ops_items:
            btn = self.create_nav_button(label, callback)
            layout.addWidget(btn)
        
        # MANAGEMENT section
        mgmt_label = QLabel("MANAGEMENT")
        mgmt_label.setStyleSheet("color: #7a8f9f; font-size: 10px; font-weight: bold; padding: 15px 15px 8px;")
        layout.addWidget(mgmt_label)
        
        mgmt_items = [
            ("👥 Patients", self.show_customers),
            ("📊 Finance", self.show_reports),
            ("👨‍💼 Users & Roles", self.show_audit_logs),
        ]
        
        for label, callback in mgmt_items:
            btn = self.create_nav_button(label, callback)
            layout.addWidget(btn)
        
        # INSIGHTS section
        insights_label = QLabel("INSIGHTS")
        insights_label.setStyleSheet("color: #7a8f9f; font-size: 10px; font-weight: bold; padding: 15px 15px 8px;")
        layout.addWidget(insights_label)
        
        insights_items = [
            ("📈 Reports", self.show_reports),
            ("⚙️ Settings", self.show_settings),
        ]
        
        for label, callback in insights_items:
            btn = self.create_nav_button(label, callback)
            layout.addWidget(btn)
        
        layout.addStretch()
        
        # User info at bottom
        user_info = QFrame()
        user_info.setStyleSheet("""
            QFrame {
                background-color: #1a3a52;
                border-radius: 6px;
                margin: 15px;
            }
        """)
        user_layout = QVBoxLayout()
        user_layout.setContentsMargins(12, 12, 12, 12)
        
        user_avatar = QLabel("AD")
        user_avatar.setAlignment(Qt.AlignCenter)
        user_avatar.setFont(QFont("Arial", 12, QFont.Bold))
        user_avatar.setStyleSheet("color: white; background-color: #17a2b8; border-radius: 4px; padding: 8px;")
        user_avatar.setFixedSize(40, 40)
        user_layout.addWidget(user_avatar, alignment=Qt.AlignCenter)
        
        self.user_name_label = QLabel("Admin User")
        self.user_name_label.setAlignment(Qt.AlignCenter)
        self.user_name_label.setFont(QFont("Arial", 11, QFont.Bold))
        self.user_name_label.setStyleSheet("color: white;")
        user_layout.addWidget(self.user_name_label)
        
        self.user_role_label = QLabel("System Administrator")
        self.user_role_label.setAlignment(Qt.AlignCenter)
        self.user_role_label.setFont(QFont("Arial", 9))
        self.user_role_label.setStyleSheet("color: #a8b8c8;")
        user_layout.addWidget(self.user_role_label)
        
        logout_btn = QPushButton("Logout")
        logout_btn.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)
        logout_btn.clicked.connect(self.logout)
        user_layout.addWidget(logout_btn)
        
        user_info.setLayout(user_layout)
        layout.addWidget(user_info)
        
        sidebar_widget.setLayout(layout)
        return sidebar_widget
    
    def create_nav_button(self, label, callback):
        """Create navigation button with custom styling"""
        btn = QPushButton(label)
        btn.setFixedHeight(44)
        btn.setCursor(Qt.PointingHandCursor)
        btn.setStyleSheet("""
            QPushButton {
                background-color: #0d1f2d;
                color: #a8b8c8;
                border: none;
                text-align: left;
                padding-left: 20px;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #1a3a52;
                color: #17a2b8;
            }
            QPushButton:pressed {
                background-color: #17a2b8;
                color: white;
            }
        """)
        btn.clicked.connect(callback)
        return btn
    
    def show_dashboard(self):
        """Show dashboard page"""
        try:
            # Clear existing pages
            while self.pages.count() > 0:
                widget = self.pages.widget(0)
                self.pages.removeWidget(widget)
                if widget:
                    widget.deleteLater()
            
            # Create and add dashboard module
            dashboard = DashboardModule()
            self.pages.addWidget(dashboard)
            self.pages.setCurrentWidget(dashboard)
            
            # Update status bar
            self.statusBar().showMessage("Dashboard loaded")
            logger.info("Dashboard module loaded")
            
        except Exception as e:
            logger.error(f"Error loading dashboard: {e}")
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.critical(self, "Error", f"Failed to load dashboard: {e}")
    
    def show_inventory(self):
        """Show inventory page"""
        try:
            # Clear existing pages
            while self.pages.count() > 0:
                widget = self.pages.widget(0)
                self.pages.removeWidget(widget)
                if widget:
                    widget.deleteLater()
            
            # Create and add inventory module
            inventory = InventoryModule()
            self.pages.addWidget(inventory)
            self.pages.setCurrentWidget(inventory)
            
            # Update status bar
            self.statusBar().showMessage("Inventory loaded")
            logger.info("Inventory module loaded")
            
        except Exception as e:
            logger.error(f"Error loading inventory: {e}")
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.critical(self, "Error", f"Failed to load inventory: {e}")
    
    def show_sales(self):
        """Show POS/Sales page"""
        try:
            # Clear existing pages
            while self.pages.count() > 0:
                widget = self.pages.widget(0)
                self.pages.removeWidget(widget)
                if widget:
                    widget.deleteLater()
            
            # Create and add sales module
            sales = SalesPosModule()
            self.pages.addWidget(sales)
            self.pages.setCurrentWidget(sales)
            
            # Update status bar
            self.statusBar().showMessage("Sales/POS loaded")
            logger.info("Sales/POS module loaded")
            
        except Exception as e:
            logger.error(f"Error loading sales: {e}")
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.critical(self, "Error", f"Failed to load sales: {e}")
    
    def show_customers(self):
        """Show customers page"""
        try:
            # Clear existing pages
            while self.pages.count() > 0:
                widget = self.pages.widget(0)
                self.pages.removeWidget(widget)
                if widget:
                    widget.deleteLater()
            
            # Create and add customers module
            customers = CustomersModule()
            self.pages.addWidget(customers)
            self.pages.setCurrentWidget(customers)
            
            # Update status bar
            self.statusBar().showMessage("Customers loaded")
            logger.info("Customers module loaded")
            
        except Exception as e:
            logger.error(f"Error loading customers: {e}")
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.critical(self, "Error", f"Failed to load customers: {e}")
    
    def show_prescriptions(self):
        """Show prescriptions page"""
        try:
            # Clear existing pages
            while self.pages.count() > 0:
                widget = self.pages.widget(0)
                self.pages.removeWidget(widget)
                if widget:
                    widget.deleteLater()
            
            # Create and add prescriptions module
            prescriptions = PrescriptionsModule()
            self.pages.addWidget(prescriptions)
            self.pages.setCurrentWidget(prescriptions)
            
            # Update status bar
            self.statusBar().showMessage("Prescriptions loaded")
            logger.info("Prescriptions module loaded")
            
        except Exception as e:
            logger.error(f"Error loading prescriptions: {e}")
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.critical(self, "Error", f"Failed to load prescriptions: {e}")
    
    def show_suppliers(self):
        """Show suppliers page"""
        try:
            # Clear existing pages
            while self.pages.count() > 0:
                widget = self.pages.widget(0)
                self.pages.removeWidget(widget)
                if widget:
                    widget.deleteLater()
            
            # Create and add suppliers module
            suppliers = SuppliersModule()
            self.pages.addWidget(suppliers)
            self.pages.setCurrentWidget(suppliers)
            
            self.statusBar().showMessage("Suppliers loaded")
            logger.info("Suppliers module loaded")
            
        except Exception as e:
            logger.error(f"Error loading suppliers: {e}")
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.critical(self, "Error", f"Failed to load suppliers: {e}")
    
    def show_audit_logs(self):
        """Show audit logs (Users & Roles) page"""
        try:
            # Clear existing pages
            while self.pages.count() > 0:
                widget = self.pages.widget(0)
                self.pages.removeWidget(widget)
                if widget:
                    widget.deleteLater()
            
            # Create and add audit logs module
            audit_logs = AuditLogsModule()
            self.pages.addWidget(audit_logs)
            self.pages.setCurrentWidget(audit_logs)
            
            self.statusBar().showMessage("Users & Roles loaded")
            logger.info("Audit logs module loaded")
            
        except Exception as e:
            logger.error(f"Error loading users & roles: {e}")
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.critical(self, "Error", f"Failed to load users & roles: {e}")
    
    def show_user_menu(self):
        """Show user menu options"""
        from PySide6.QtWidgets import QMenu
        menu = QMenu()
        menu.addAction("My Profile")
        menu.addAction("Change Password")
        menu.addSeparator()
        menu.addAction("Logout", self.logout)
        menu.exec(self.user_btn.mapToGlobal(self.user_btn.rect().bottomLeft()))
    
    def update_clock(self):
        """Update datetime label"""
        current_time = datetime.now().strftime("%b %d, %Y • %I:%M %p")
        self.datetime_label.setText(current_time)
    
    def logout(self):
        """Logout user and return to login"""
        logger.info(f"User {self.current_user.username if self.current_user else 'Unknown'} logged out")
        self.close()
        from ui.modules.login import LoginWindow
        login_window = LoginWindow()
        login_window.show()
    
    def apply_styles(self):
        """Apply application styles"""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            QStatusBar {
                background-color: #2c3e50;
                color: white;
            }
        """)
        
        # Update user info if available
        if self.current_user:
            name_parts = self.current_user.first_name or self.current_user.username
            self.user_btn.setText(name_parts.split()[0] if name_parts else "User")
            self.user_name_label.setText(f"{self.current_user.first_name or ''} {self.current_user.last_name or ''}".strip() or self.current_user.username)
            self.user_role_label.setText(self.current_user.role.title() if self.current_user.role else "User")
            
            # Set avatar initials
            initials = ""
            if self.current_user.first_name:
                initials += self.current_user.first_name[0]
            if self.current_user.last_name:
                initials += self.current_user.last_name[0]
            if not initials:
                initials = self.current_user.username[:2].upper()
            
            # Find user avatar label in sidebar
            for widget in self.sidebar.findChildren(QLabel):
                if widget.text() in ["AD", "User", "PM", "CS"]:
                    widget.setText(initials.upper())
                    break
        """Show reports page"""
        try:
            # Clear existing pages
            while self.pages.count() > 0:
                widget = self.pages.widget(0)
                self.pages.removeWidget(widget)
                if widget:
                    widget.deleteLater()
            
            # Create and add reports module
            reports = ReportsModule()
            self.pages.addWidget(reports)
            self.pages.setCurrentWidget(reports)
            
            # Update status bar
            self.statusBar().showMessage("Reports loaded")
            logger.info("Reports module loaded")
            
        except Exception as e:
            logger.error(f"Error loading reports: {e}")
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.critical(self, "Error", f"Failed to load reports: {e}")
    
    def show_settings(self):
        """Show settings page"""
        try:
            # Clear existing pages
            while self.pages.count() > 0:
                widget = self.pages.widget(0)
                self.pages.removeWidget(widget)
                if widget:
                    widget.deleteLater()
            
            # Create and add settings module
            settings = SettingsModule()
            self.pages.addWidget(settings)
            self.pages.setCurrentWidget(settings)
            
            # Update status bar
            self.statusBar().showMessage("Settings loaded")
            logger.info("Settings module loaded")
            
        except Exception as e:
            logger.error(f"Error loading settings: {e}")
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.critical(self, "Error", f"Failed to load settings: {e}")
    
    def show_reports(self):
        """Show reports page"""
        try:
            # Clear existing pages
            while self.pages.count() > 0:
                widget = self.pages.widget(0)
                self.pages.removeWidget(widget)
                if widget:
                    widget.deleteLater()
            
            # Create and add reports module
            reports = ReportsModule()
            self.pages.addWidget(reports)
            self.pages.setCurrentWidget(reports)
            
            # Update status bar
            self.statusBar().showMessage("Reports loaded")
            logger.info("Reports module loaded")
            
        except Exception as e:
            logger.error(f"Error loading reports: {e}")
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.critical(self, "Error", f"Failed to load reports: {e}")