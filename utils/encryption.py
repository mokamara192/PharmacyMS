import bcrypt
import hashlib
from cryptography.fernet import Fernet
import os


class EncryptionManager:
    """Handle data encryption and password hashing"""
    
    def __init__(self):
        # Load or create encryption key
        self.key_file = 'resources/.secret_key'
        self.cipher = self._load_cipher()
    
    def _load_cipher(self):
        """Load or create encryption cipher"""
        if os.path.exists(self.key_file):
            with open(self.key_file, 'rb') as f:
                key = f.read()
        else:
            key = Fernet.generate_key()
            os.makedirs(os.path.dirname(self.key_file), exist_ok=True)
            with open(self.key_file, 'wb') as f:
                f.write(key)
        
        return Fernet(key)
    
    @staticmethod
    def hash_password(password: str) -> str:
        """Hash password using bcrypt"""
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    @staticmethod
    def verify_password(password: str, password_hash: str) -> bool:
        """Verify password against hash"""
        return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))
    
    def encrypt_data(self, data: str) -> str:
        """Encrypt sensitive data"""
        return self.cipher.encrypt(data.encode()).decode()
    
    def decrypt_data(self, encrypted_data: str) -> str:
        """Decrypt encrypted data"""
        return self.cipher.decrypt(encrypted_data.encode()).decode()

# Module-level functions
_encryption_manager = EncryptionManager()

def hash_password(password: str) -> str:
    return _encryption_manager.hash_password(password)

def verify_password(password: str, password_hash: str) -> bool:
    return _encryption_manager.verify_password(password, password_hash)

def encrypt_data(data: str) -> str:
    return _encryption_manager.encrypt_data(data)

def decrypt_data(encrypted_data: str) -> str:
    return _encryption_manager.decrypt_data(encrypted_data)