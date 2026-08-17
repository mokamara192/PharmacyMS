from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton
from PySide6.QtCore import Qt


class SearchWidget(QWidget):
    """Reusable search widget"""
    
    def __init__(self, placeholder_text="Search..."):
        super().__init__()
        self.init_ui(placeholder_text)
    
    def init_ui(self, placeholder_text):
        layout = QHBoxLayout()
        
        self.search_label = QLabel("Search:")
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(placeholder_text)
        
        layout.addWidget(self.search_label)
        layout.addWidget(self.search_input)
        
        self.setLayout(layout)
    
    def get_text(self):
        return self.search_input.text()
    
    def set_text(self, text):
        self.search_input.setText(text)


class StatusBarWidget(QWidget):
    """Reusable status bar widget"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        layout = QHBoxLayout()
        
        self.status_label = QLabel("Ready")
        self.clock_label = QLabel("")
        
        layout.addWidget(self.status_label)
        layout.addStretch()
        layout.addWidget(self.clock_label)
        
        self.setLayout(layout)
    
    def set_status(self, status):
        self.status_label.setText(status)
    
    def set_clock(self, time_str):
        self.clock_label.setText(time_str)


class ActionButton(QWidget):
    """Reusable action button widget"""
    
    def __init__(self, text, icon=None):
        super().__init__()
        self.init_ui(text, icon)
    
    def init_ui(self, text, icon):
        layout = QHBoxLayout()
        
        self.button = QPushButton(text)
        if icon:
            self.button.setIcon(icon)
        
        layout.addWidget(self.button)
        self.setLayout(layout)
    
    def clicked(self):
        return self.button.clicked
    
    def set_enabled(self, enabled):
        self.button.setEnabled(enabled)