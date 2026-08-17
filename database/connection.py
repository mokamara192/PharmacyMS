import os
import sqlite3
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from database.models import Base
from config import DATABASE_PATH


class DatabaseManager:
    """Manage database connections and operations"""
    
    def __init__(self, db_path=DATABASE_PATH):
        self.db_path = db_path
        self.engine = None
        self.SessionLocal = None
    
    def initialize(self):
        """Initialize database connection and create tables"""
        # Create database directory if not exists
        db_dir = os.path.dirname(self.db_path)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir, exist_ok=True)
        
        # Create SQLite connection string
        connection_string = f'sqlite:///{self.db_path}'
        
        # Create engine with connection pooling disabled for SQLite
        self.engine = create_engine(
            connection_string,
            connect_args={'check_same_thread': False},
            echo=False  # Set to True for SQL debugging
        )
        
        # Create all tables
        Base.metadata.create_all(self.engine)
        
        # Create session factory
        self.SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=self.engine
        )
        
        return self.engine
    
    def get_session(self) -> Session:
        """Get a new database session"""
        if not self.SessionLocal:
            self.initialize()
        return self.SessionLocal()
    
    def close_session(self, session: Session):
        """Close a database session"""
        if session:
            session.close()

# Global database manager instance
db_manager = DatabaseManager()


def get_db_session() -> Session:
    """Dependency injection for database sessions"""
    return db_manager.get_session()