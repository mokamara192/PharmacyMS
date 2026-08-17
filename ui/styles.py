from PySide6.QtCore import QFile


def load_stylesheet(file_path):
    """Load QSS stylesheet from file"""
    try:
        file = QFile(file_path)
        if file.exists():
            file.open(QFile.ReadOnly | QFile.Text)
            stream = file.readAll()
            file.close()
            return str(stream, 'utf-8')
        else:
            return ""
    except Exception as e:
        print(f"Error loading stylesheet: {e}")
        return ""


def get_default_stylesheet():
    """Get default application stylesheet"""
    return """
/* Default Application Styles */
QMainWindow {
    background-color: #f5f5f5;
}

QLabel {
    color: #333333;
    font-family: 'Segoe UI', 'Arial', sans-serif;
}

QPushButton {
    background-color: #1f4788;
    color: white;
    border: none;
    padding: 8px 16px;
    border-radius: 4px;
    font-family: 'Segoe UI', 'Arial', sans-serif;
}

QPushButton:hover {
    background-color: #2a5cb0;
}

QPushButton:pressed {
    background-color: #153666;
}

QLineEdit {
    padding: 6px;
    border: 1px solid #cccccc;
    border-radius: 4px;
    background-color: white;
}

QTableWidget {
    gridline-color: #e0e0e0;
    alternate-background-color: #f9f9f9;
}

QHeaderView::section {
    background-color: #1f4788;
    color: white;
    padding: 6px;
    border: 1px solid #153666;
}

QStatusBar {
    background-color: #2c3e50;
    color: white;
}
"""