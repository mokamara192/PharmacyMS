# Utils package initialization

# Import utility modules for easy access
from .encryption import hash_password, verify_password, encrypt_data, decrypt_data
from .backup import BackupManager
from .logger import setup_logging, get_logger