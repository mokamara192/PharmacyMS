import pytest
from database.models import User, Product, Customer, Supplier


def test_user_model(db_session):
    """Test User model creation"""
    user = User(
        username='testuser',
        password_hash='hash123',
        first_name='Test',
        last_name='User',
        email='test@example.com',
        role='admin'
    )
    db_session.add(user)
    db_session.commit()
    
    retrieved = db_session.query(User).filter_by(username='testuser').first()
    assert retrieved is not None
    assert retrieved.email == 'test@example.com'


def test_product_model(db_session):
    """Test Product model creation"""
    product = Product(
        name='Test Product',
        sku='TEST-001',
        unit_price=10.0
    )
    db_session.add(product)
    db_session.commit()
    
    retrieved = db_session.query(Product).filter_by(sku='TEST-001').first()
    assert retrieved is not None
    assert retrieved.name == 'Test Product'


def test_customer_model(db_session):
    """Test Customer model creation"""
    customer = Customer(
        name='Test Customer',
        phone='123-456-7890'
    )
    db_session.add(customer)
    db_session.commit()
    
    retrieved = db_session.query(Customer).filter_by(name='Test Customer').first()
    assert retrieved is not None
    assert retrieved.phone == '123-456-7890'


def test_supplier_model(db_session):
    """Test Supplier model creation"""
    supplier = Supplier(
        name='Test Supplier',
        phone='098-765-4321'
    )
    db_session.add(supplier)
    db_session.commit()
    
    retrieved = db_session.query(Supplier).filter_by(name='Test Supplier').first()
    assert retrieved is not None
    assert retrieved.phone == '098-765-4321'