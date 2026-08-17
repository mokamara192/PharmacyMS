import logging
import os
from config import LOG_FILE, LOG_LEVEL


def setup_logging():
    """Setup application logging"""
    # Create logs directory if not exists
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    
    # Configure logging
    logging.basicConfig(
        level=getattr(logging, LOG_LEVEL),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(LOG_FILE),
            logging.StreamHandler()
        ]
    )


def get_logger(name):
    """Get a logger instance"""
    return logging.getLogger(name)