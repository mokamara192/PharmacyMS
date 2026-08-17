import os
from pathlib import Path

# Application directories
APP_ROOT = Path(__file__).parent
DATABASE_PATH = str(APP_ROOT / "resources" / "pharmacy.db")
BACKUP_DIR = str(APP_ROOT / "resources" / "backups")
EXPORT_DIR = str(APP_ROOT / "resources" / "exports")
LOG_DIR = str(APP_ROOT / "resources" / "logs")

# Create directories if not exist
for directory in [BACKUP_DIR, EXPORT_DIR, LOG_DIR]:
    os.makedirs(directory, exist_ok=True)

# Application settings
APP_NAME = "Pharmacy Management System"
APP_VERSION = "1.0.0"
APP_AUTHOR = "Pharmacy Dev Team"

# Database
DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

# Logging
LOG_LEVEL = "INFO"
LOG_FILE = os.path.join(LOG_DIR, "pharmacy.log")

# UI
UI_THEME = "default"
WINDOW_WIDTH = 1600
WINDOW_HEIGHT = 900

# Features
AUTO_BACKUP_ENABLED = True
AUTO_BACKUP_TIME = "22:00"
EXPIRY_WARNING_DAYS = 30
LOW_STOCK_THRESHOLD = 10

# Security
PASSWORD_MIN_LENGTH = 6
SESSION_TIMEOUT_MINUTES = 30