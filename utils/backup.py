import shutil
import os
import sqlite3
import gzip
from datetime import datetime
from pathlib import Path
from utils.logger import get_logger
from config import DATABASE_PATH, BACKUP_DIR

logger = get_logger(__name__)


class BackupManager:
    """Handle database backup and restore operations"""
    
    @staticmethod
    def create_backup(compress=True):
        """Create database backup"""
        try:
            # Create backup directory if not exists
            os.makedirs(BACKUP_DIR, exist_ok=True)
            
            # Generate backup filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_file = os.path.join(BACKUP_DIR, f"pharmacy_backup_{timestamp}.db")
            
            # Copy database file
            shutil.copy2(DATABASE_PATH, backup_file)
            
            # Compress if requested
            if compress:
                compressed_file = backup_file + '.gz'
                with open(backup_file, 'rb') as f_in:
                    with gzip.open(compressed_file, 'wb') as f_out:
                        f_out.write(f_in.read())
                os.remove(backup_file)
                backup_file = compressed_file
            
            file_size = os.path.getsize(backup_file)
            logger.info(f"Backup created: {backup_file} ({file_size} bytes)")
            
            return {
                'success': True,
                'file': backup_file,
                'size': file_size,
                'timestamp': timestamp
            }
        
        except Exception as e:
            logger.error(f"Backup failed: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    @staticmethod
    def restore_backup(backup_file):
        """Restore database from backup"""
        try:
            if not os.path.exists(backup_file):
                raise FileNotFoundError(f"Backup file not found: {backup_file}")
            
            # Handle compressed files
            if backup_file.endswith('.gz'):
                import gzip
                temp_file = backup_file[:-3]
                with gzip.open(backup_file, 'rb') as f_in:
                    with open(temp_file, 'wb') as f_out:
                        f_out.write(f_in.read())
                restore_file = temp_file
            else:
                restore_file = backup_file
            
            # Backup current database
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            current_backup = os.path.join(
                BACKUP_DIR, 
                f"pharmacy_backup_before_restore_{timestamp}.db"
            )
            shutil.copy2(DATABASE_PATH, current_backup)
            
            # Restore from backup
            shutil.copy2(restore_file, DATABASE_PATH)
            
            logger.info(f"Database restored from {backup_file}")
            
            return {
                'success': True,
                'message': 'Database restored successfully',
                'backup_of_current': current_backup
            }
        
        except Exception as e:
            logger.error(f"Restore failed: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    @staticmethod
    def list_backups():
        """List available backups"""
        try:
            backups = []
            for file in os.listdir(BACKUP_DIR):
                if file.startswith('pharmacy_backup_') and file.endswith('.db.gz'):
                    filepath = os.path.join(BACKUP_DIR, file)
                    size = os.path.getsize(filepath)
                    mtime = os.path.getmtime(filepath)
                    mtime_str = datetime.fromtimestamp(mtime).strftime('%Y-%m-%d %H:%M:%S')
                    
                    backups.append({
                        'filename': file,
                        'path': filepath,
                        'size': size,
                        'modified': mtime_str
                    })
            
            return sorted(backups, key=lambda x: x['modified'], reverse=True)
        
        except Exception as e:
            logger.error(f"Error listing backups: {e}")
            return []
    
    @staticmethod
    def schedule_auto_backup(hour=22, minute=0):
        """Schedule automatic daily backup"""
        import schedule
        
        def backup_job():
            result = BackupManager.create_backup()
            if result['success']:
                logger.info(f"Auto backup successful: {result['file']}")
            else:
                logger.error(f"Auto backup failed: {result['error']}")
        
        schedule.every().day.at(f"{hour:02d}:{minute:02d}").do(backup_job)
        logger.info(f"Auto backup scheduled for {hour:02d}:{minute:02d}")