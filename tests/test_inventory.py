import pytest
from database.models import Product, Batch
from business_logic.inventory import InventoryManager


def test_add_product(db_session):
    """Test adding a product"""
    product = Product(
        name='Test Medicine',
        sku='TEST-001',
        unit_price=10.0
    )
    db_session.add(product)
    db_session.commit()
    
    retrieved = db_session.query(Product).filter_by(sku='TEST-001').first()
    assert retrieved is not None
    assert retrieved.name == 'Test Medicine'


def test_inventory_stock_level(db_session):
    """Test stock level calculation"""
    product = Product(name='Test', sku='T-001', unit_price=5.0)
    db_session.add(product)
    db_session.commit()
    
    batch = Batch(
        product_id=product.id,
        batch_number='B001',
        quantity=100,
        purchase_price=5.0
    )
    db_session.add(batch)
    db_session.commit()
    
    manager = InventoryManager()
    stock = manager.get_stock_level(product.id)
    assert stock == 100


def test_low_stock_products(db_session):
    """Test low stock products detection"""
    product = Product(name='Low Stock Test', sku='LOW-001', unit_price=10.0, reorder_level=50)
    db_session.add(product)
    db_session.commit()
    
    batch = Batch(
        product_id=product.id,
        batch_number='B001',
        quantity=40,
        purchase_price=5.0
    )
    db_session.add(batch)
    db_session.commit()
    
    manager = InventoryManager()
    low_stock = manager.get_low_stock_products(threshold=50)
    assert len(low_stock) == 1
    assert low_stock[0]['product_name'] == 'Low Stock Test'


def test_expiry_alerts(db_session):
    """Test expiry alerts"""
    from datetime import datetime, timedelta
    
    product = Product(name='Expiring Test', sku='EXP-001', unit_price=10.0)
    db_session.add(product)
    db_session.commit()
    
    # Create batch expiring in 20 days (should show up with 30-day threshold)
    batch = Batch(
        product_id=product.id,
        batch_number='B001',
        quantity=100,
        purchase_price=5.0,
        expiry_date=datetime.utcnow() + timedelta(days=20)
    )
    db_session.add(batch)
    db_session.commit()
    
    manager = InventoryManager()
    alerts = manager.get_expiry_alerts(days_ahead=30)
    assert len(alerts) == 1
    assert alerts[0]['product_name'] == 'Expiring Test'
    assert alerts[0]['urgency'] == 'warning'