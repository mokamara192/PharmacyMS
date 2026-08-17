from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QLabel, QMessageBox, QCheckBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QIcon
from database.connection import db_manager
from database.models import User
from utils.encryption import verify_password
from utils.logger import get_logger
from config import APP_NAME, APP_VERSION, APP_AUTHOR
from datetime import datetime

logger = get_logger(__name__)


class LoginWindow(QMainWindow):
    """Modern login screen with PharmaCare Pro design"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"{APP_NAME} - Login")
        self.setGeometry(100, 100, 1200, 700)
        self.current_user = None
        self.setWindowIcon(QIcon())
        self.init_ui()
        self.apply_styles()
    
    def init_ui(self):
        """Initialize modern login UI"""
        central_widget = QWidget()
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Left panel - Branding
        left_panel = self.create_left_panel()
        main_layout.addWidget(left_panel)
        
        # Right panel - Login form
        right_panel = self.create_right_panel()
        main_layout.addWidget(right_panel)
        
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)
    
    def create_left_panel(self):
        """Create left branding panel"""
        panel = QWidget()
        panel.setStyleSheet("""
            QWidget {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:1,
                    stop:0 #0d1f2d,
                    stop:1 #1a3a52
                );
            }
        """)
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(30)
        
        # Logo placeholder (using colored box instead)
        logo_box = QWidget()
        logo_box.setFixedSize(120, 120)
        logo_box.setStyleSheet("""
            QWidget {
                background-color: #17a2b8;
                border-radius: 20px;
            }
        """)
        logo_layout = QVBoxLayout(logo_box)
        plus_label = QLabel("+")
        plus_label.setFont(QFont("Arial", 60, QFont.Bold))
        plus_label.setAlignment(Qt.AlignCenter)
        plus_label.setStyleSheet("color: white;")
        logo_layout.addWidget(plus_label)
        logo_layout.setContentsMargins(0, 0, 0, 0)
        
        layout.addWidget(logo_box, alignment=Qt.AlignCenter)
        
        # Brand name from config
        app_name_parts = APP_NAME.split()
        first_part = app_name_parts[0] if len(app_name_parts) > 0 else APP_NAME
        remaining_parts = " ".join(app_name_parts[1:]) if len(app_name_parts) > 1 else ""
        
        brand_name = QLabel(first_part)
        brand_name.setFont(QFont("Arial", 44, QFont.Bold))
        brand_name.setStyleSheet("color: white;")
        brand_name.setAlignment(Qt.AlignCenter)
        layout.addWidget(brand_name)
        
        if remaining_parts:
            care_pro = QLabel(remaining_parts)
            care_pro.setFont(QFont("Arial", 44, QFont.Bold))
            care_pro.setStyleSheet("color: #17a2b8;")
            care_pro.setAlignment(Qt.AlignCenter)
            layout.addWidget(care_pro)
        
        # Tagline from author
        tagline = QLabel(APP_AUTHOR)
        tagline.setFont(QFont("Arial", 12))
        tagline.setStyleSheet("color: #a8b8c8;")
        tagline.setAlignment(Qt.AlignCenter)
        layout.addWidget(tagline)
        
        layout.addStretch()
        
        panel.setLayout(layout)
        return panel
    
    def create_right_panel(self):
        """Create right login form panel"""
        panel = QWidget()
        panel.setStyleSheet("background-color: #ffffff;")
        layout = QVBoxLayout()
        layout.setContentsMargins(60, 60, 60, 60)
        layout.setSpacing(20)
        
        # Welcome heading
        heading = QLabel("Welcome Back")
        heading.setFont(QFont("Arial", 32, QFont.Bold))
        heading.setStyleSheet("color: #1a1a1a;")
        layout.addWidget(heading)
        
        # Subheading
        subheading = QLabel("Sign in to your pharmacy management account")
        subheading.setFont(QFont("Arial", 12))
        subheading.setStyleSheet("color: #666666;")
        layout.addWidget(subheading)
        
        layout.addSpacing(30)
        
        # Username field
        username_label = QLabel("USERNAME / EMAIL")
        username_label.setFont(QFont("Arial", 10, QFont.Bold))
        username_label.setStyleSheet("color: #333333;")
        layout.addWidget(username_label)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("admin@pharmacare.com")
        self.username_input.setFixedHeight(45)
        self.username_input.setStyleSheet("""
            QLineEdit {
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                padding: 10px 15px;
                font-size: 13px;
                background-color: #f8f9fa;
                color: #000000;
            }
            QLineEdit:focus {
                border: 2px solid #17a2b8;
                background-color: #ffffff;
                color: #000000;
            }
        """)
        layout.addWidget(self.username_input)
        
        # Password field
        password_label = QLabel("PASSWORD")
        password_label.setFont(QFont("Arial", 10, QFont.Bold))
        password_label.setStyleSheet("color: #333333;")
        layout.addWidget(password_label)
        
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setFixedHeight(45)
        self.password_input.setStyleSheet("""
            QLineEdit {
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                padding: 10px 15px;
                font-size: 13px;
                background-color: #f8f9fa;
                color: #000000;
            }
            QLineEdit:focus {
                border: 2px solid #17a2b8;
                background-color: #ffffff;
                color: #000000;
            }
        """)
        self.password_input.returnPressed.connect(self.login)
        layout.addWidget(self.password_input)
        
        # Remember me checkbox and forgot password
        checkbox_layout = QHBoxLayout()
        self.remember_checkbox = QCheckBox("Remember me")
        self.remember_checkbox.setFont(QFont("Arial", 10))
        self.remember_checkbox.setStyleSheet("""
            QCheckBox {
                color: #333333;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
            }
            QCheckBox::indicator:checked {
                background-color: #17a2b8;
            }
        """)
        checkbox_layout.addWidget(self.remember_checkbox)
        checkbox_layout.addStretch()
        
        forgot_link = QPushButton("Forgot Password?")
        forgot_link.setFont(QFont("Arial", 10))
        forgot_link.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #17a2b8;
                border: none;
                text-decoration: underline;
            }
            QPushButton:hover {
                color: #138496;
            }
        """)
        forgot_link.clicked.connect(self.show_forgot_password)
        checkbox_layout.addWidget(forgot_link)
        layout.addLayout(checkbox_layout)
        
        layout.addSpacing(10)
        
        # Sign in button
        signin_btn = QPushButton("Sign In")
        signin_btn.setFixedHeight(50)
        signin_btn.setFont(QFont("Arial", 12, QFont.Bold))
        signin_btn.setStyleSheet("""
            QPushButton {
                background-color: #17a2b8;
                color: white;
                border: none;
                border-radius: 6px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #138496;
            }
            QPushButton:pressed {
                background-color: #0f6674;
            }
        """)
        signin_btn.clicked.connect(self.login)
        layout.addWidget(signin_btn)
        
        layout.addStretch()
        
        # Version info from config
        version_label = QLabel(f"v{APP_VERSION} • {APP_NAME} © 2026")
        version_label.setFont(QFont("Arial", 9))
        version_label.setStyleSheet("color: #999999;")
        version_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(version_label)
        
        panel.setLayout(layout)
        return panel
    
    def login(self):
        """Authenticate user and auto-assign role"""
        username = self.username_input.text().strip()
        password = self.password_input.text()
        
        if not username or not password:
            QMessageBox.warning(self, "Validation Error", "Please enter username and password")
            return
        
        try:
            session = db_manager.get_session()
            user = session.query(User).filter(
                (User.username == username) | (User.email == username)
            ).first()
            
            if user and verify_password(password, user.password_hash) and user.is_active:
                # Update last login timestamp
                user.last_login = datetime.utcnow()
                session.commit()
                
                self.current_user = user
                logger.info(f"User logged in: {username} (Role: {user.role})")
                session.close()
                self.login_success()
            else:
                QMessageBox.warning(self, "Login Failed", "Invalid username/email or password")
                self.password_input.clear()
                logger.warning(f"Failed login attempt for: {username}")
                session.close()
        
        except Exception as e:
            logger.error(f"Login error: {e}")
            QMessageBox.critical(self, "Error", f"Login error: {str(e)}")
    
    def show_forgot_password(self):
        """Show forgot password dialog"""
        QMessageBox.information(
            self, 
            "Forgot Password", 
            "Please contact your system administrator to reset your password."
        )
    
    def login_success(self):
        """Handle successful login - auto-assign role from database"""
        try:
            from ui.main_window import MainWindow
            
            # Role is already set in the database, no need to ask user
            logger.info(f"User {self.current_user.username} authenticated as {self.current_user.role}")
            
            self.main_window = MainWindow()
            self.main_window.current_user = self.current_user
            self.main_window.apply_styles()  # Update UI with user info
            self.main_window.show_dashboard()  # Show dashboard on login
            self.main_window.show()
            self.close()
        except Exception as e:
            logger.error(f"Error opening main window: {e}")
            QMessageBox.critical(self, "Error", f"Error loading application: {str(e)}")
    
    def apply_styles(self):
        """Apply overall window styling"""
        self.setStyleSheet("""
            QMainWindow {
                background-color: white;
            }
        """)