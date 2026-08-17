from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QTableWidget, QTableWidgetItem, QTextEdit
)
from PySide6.QtCore import Qt
from utils.backup import BackupManager
from utils.logger import get_logger

logger = get_logger(__name__)


class BackupDialog(QDialog):
    """Backup/Restore dialog"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Backup & Restore")
        self.setModal(True)
        self.resize(700, 500)
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Backup section
        backup_group = QVBoxLayout()
        backup_group.addWidget(QLabel("Backup Database"))
        
        backup_layout = QHBoxLayout()
        backup_layout.addWidget(QLabel("Backup Location:"))
        self.backup_location_input = QLineEdit()
        self.backup_location_input.setText("resources/backups")
        backup_layout.addWidget(self.backup_location_input)
        
        backup_btn = QPushButton("Create Backup")
        backup_btn.clicked.connect(self.create_backup)
        backup_layout.addWidget(backup_btn)
        
        backup_group.addLayout(backup_layout)
        
        # Backup status
        self.backup_status = QLabel("Ready to create backup")
        backup_group.addWidget(self.backup_status)
        
        layout.addLayout(backup_group)
        
        # Available backups
        layout.addWidget(QLabel("Available Backups:"))
        
        self.backups_table = QTableWidget()
        self.backups_table.setColumnCount(4)
        self.backups_table.setHorizontalHeaderLabels([
            'Filename', 'Size', 'Modified', 'Actions'
        ])
        layout.addWidget(self.backups_table)
        
        # Load available backups
        self.load_backups()
        
        # Restore section
        restore_group = QVBoxLayout()
        restore_group.addWidget(QLabel("Restore Database"))
        
        restore_layout = QHBoxLayout()
        restore_layout.addWidget(QLabel("Select Backup:"))
        
        self.restore_combo = QComboBox()
        restore_layout.addWidget(self.restore_combo)
        
        restore_btn = QPushButton("Restore Database")
        restore_btn.clicked.connect(self.restore_database)
        restore_layout.addWidget(restore_btn)
        
        restore_group.addLayout(restore_layout)
        
        layout.addLayout(restore_group)
        
        # Buttons
        button_layout = QHBoxLayout()
        self.close_btn = QPushButton("Close")
        self.close_btn.clicked.connect(self.reject)
        button_layout.addWidget(self.close_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
    
    def create_backup(self):
        """Create database backup"""
        try:
            result = BackupManager.create_backup()
            if result['success']:
                self.backup_status.setText(f"✓ Backup created: {result['file']} ({result['size']} bytes)")
                logger.info(f"Backup created: {result['file']}")
                # Refresh backups list
                self.load_backups()
            else:
                self.backup_status.setText(f"✗ Backup failed: {result['error']}")
                logger.error(f"Backup failed: {result['error']}")
        except Exception as e:
            self.backup_status.setText(f"✗ Backup error: {e}")
            logger.error(f"Backup error: {e}")
    
    def load_backups(self):
        """Load available backups"""
        try:
            backups = BackupManager.list_backups()
            
            self.backups_table.setRowCount(len(backups))
            
            for row, backup in enumerate(backups):
                self.backups_table.setItem(row, 0, QTableWidgetItem(backup['filename']))
                self.backups_table.setItem(row, 1, QTableWidgetItem(f"{backup['size']} bytes"))
                self.backups_table.setItem(row, 2, QTableWidgetItem(backup['modified']))
                
                # Add restore button
                restore_btn = QPushButton("Restore")
                restore_btn.clicked.connect(lambda checked, b=backup: self.restore_single_backup(b))
                self.backups_table.setCellWidget(row, 3, restore_btn)
            
            # Populate restore combo
            self.restore_combo.clear()
            for backup in backups:
                self.restore_combo.addItem(backup['filename'])
            
            logger.info(f"Loaded {len(backups)} backups")
        except Exception as e:
            logger.error(f"Error loading backups: {e}")
            self.backup_status.setText(f"Error loading backups: {e}")
    
    def restore_single_backup(self, backup):
        """Restore single backup"""
        try:
            result = BackupManager.restore_backup(backup['path'])
            if result['success']:
                self.backup_status.setText(f"✓ Restored from {backup['filename']}")
                logger.info(f"Restored from {backup['filename']}")
            else:
                self.backup_status.setText(f"✗ Restore failed: {result['error']}")
                logger.error(f"Restore failed: {result['error']}")
        except Exception as e:
            self.backup_status.setText(f"✗ Restore error: {e}")
            logger.error(f"Restore error: {e}")
    
    def restore_database(self):
        """Restore database from selected backup"""
        if self.restore_combo.currentIndex() < 0:
            return
        
        backup_name = self.restore_combo.currentText()
        try:
            # Find the backup
            backups = BackupManager.list_backups()
            backup = next((b for b in backups if b['filename'] == backup_name), None)
            
            if backup:
                result = BackupManager.restore_backup(backup['path'])
                if result['success']:
                    self.backup_status.setText(f"✓ Restored from {backup_name}")
                    logger.info(f"Restored from {backup_name}")
                else:
                    self.backup_status.setText(f"✗ Restore failed: {result['error']}")
                    logger.error(f"Restore failed: {result['error']}")
        except Exception as e:
            self.backup_status.setText(f"✗ Restore error: {e}")
            logger.error(f"Restore error: {e}")