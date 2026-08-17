import pytest
import os
import tempfile
from database.connection import DatabaseManager, db_manager
from database.models import Base


@pytest.fixture(scope="session")
def test_database():
    """Create temporary test database"""
    temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
    temp_db.close()
    
    # Create database manager with test path
    test_manager = DatabaseManager(temp_db.name)
    test_manager.initialize()
    
    yield test_manager
    
    # Cleanup
    os.unlink(temp_db.name)


@pytest.fixture
def db_session(test_database):
    """Create test session"""
    session = test_database.get_session()
    yield session
    session.close()