import sys
import logging
from pathlib import Path
from PySide6.QtWidgets import QApplication, QMessageBox
from database.init_db import initialize_database
from database.connection import db_manager
from ui.modules.login import LoginWindow
from utils.backup import BackupManager
from utils.logger import setup_logging
import schedule
import threading

# Setup logging
setup_logging()
logger = logging.getLogger(__name__)


def initialize_app():
    """Initialize application"""
    try:
        logger.info("=" * 50)
        logger.info("Pharmacy Management System Starting")
        logger.info("=" * 50)
        
        # Initialize database
        logger.info("Initializing database...")
        initialize_database()
        
        # Create backups directory
        Path('resources/backups').mkdir(parents=True, exist_ok=True)
        Path('resources/exports').mkdir(parents=True, exist_ok=True)
        Path('resources/logs').mkdir(parents=True, exist_ok=True)
        
        # Create initial backup
        logger.info("Creating backup...")
        backup_result = BackupManager.create_backup()
        if backup_result['success']:
            logger.info(f"Backup created: {backup_result['file']}")
        
        logger.info("Application initialized successfully")
        return True
    
    except Exception as e:
        logger.error(f"Initialization error: {e}", exc_info=True)
        return False


def run_scheduler():
    """Run background scheduler for auto-backup"""
    import time
    while True:
        schedule.run_pending()
        time.sleep(60)


def main():
    """Main application entry point"""
    app = QApplication(sys.argv)
    
    # Initialize application
    if not initialize_app():
        QMessageBox.critical(None, "Error", "Failed to initialize application")
        sys.exit(1)
    
    # Schedule auto-backup in background thread
    scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
    scheduler_thread.start()
    
    # Show login window
    login_window = LoginWindow()
    login_window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()