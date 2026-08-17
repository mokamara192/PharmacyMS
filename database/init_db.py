from datetime import datetime, timedelta
from database.connection import db_manager
from database.models import (
    User, Product, Batch, Customer, Supplier, 
    SystemSetting, Prescription, PrescriptionItem
)
from utils.encryption import hash_password


def initialize_database():
    """Initialize database with tables and sample data"""
    engine = db_manager.initialize()
    session = db_manager.get_session()
    
    try:
        # Create default admin user if not exists
        admin_user = session.query(User).filter_by(username='admin').first()
        if not admin_user:
            admin = User(
                username='admin',
                password_hash=hash_password('admin123'),
                first_name='System',
                last_name='Administrator',
                email='admin@pharmacy.local',
                role='admin',
                is_active=True
            )
            session.add(admin)
            session.commit()
            print("✓ Default admin user created (username: admin, password: admin123)")
        
        # Initialize system settings
        settings = {
            'pharmacy_name': ('Pharmacy Name', 'string', 'My Pharmacy'),
            'pharmacy_license': ('License Number', 'string', 'LIC-123456'),
            'pharmacy_phone': ('Phone Number', 'string', '+232-75-0100111'),
            'pharmacy_address': ('Address', 'string', '123 Main St'),
            'tax_rate': ('Tax Rate (%)', 'float', '10.0'),
            'low_stock_threshold': ('Low Stock Alert Level', 'integer', '10'),
            'expiry_warning_days': ('Days Before Expiry to Warn', 'integer', '30'),
            'auto_backup_enabled': ('Enable Auto Backup', 'boolean', 'true'),
            'auto_backup_time': ('Auto Backup Time (HH:MM)', 'string', '22:00'),
        }
        
        for key, (description, dtype, default_value) in settings.items():
            existing = session.query(SystemSetting).filter_by(key=key).first()
            if not existing:
                setting = SystemSetting(
                    key=key,
                    value=default_value,
                    data_type=dtype,
                    description=description
                )
                session.add(setting)
        
        session.commit()
        print("✓ System settings initialized")
        
        # Create sample data
        create_sample_data(session)
        
        print("✓ Database initialized successfully")
        
    except Exception as e:
        session.rollback()
        print(f"✗ Error initializing database: {e}")
        raise
    finally:
        session.close()


def create_sample_data(session):
    """Create sample data for testing"""
    # Check if sample data already exists
    if session.query(Product).count() > 0:
        return
    
    # Sample products
    products = [
        Product(name='Amoxicillin 500mg', sku='AMX-500', barcode='5901234123457',
                category='Antibiotics', manufacturer='Pharma Inc', unit_price=2.50,
                requires_prescription=True, reorder_level=50),
        Product(name='Paracetamol 500mg', sku='PAR-500', barcode='5901234123458',
                category='Painkillers', manufacturer='Health Corp', unit_price=1.00,
                reorder_level=100),
        Product(name='Ibuprofen 200mg', sku='IBU-200', barcode='5901234123459',
                category='Painkillers', manufacturer='Health Corp', unit_price=0.75,
                reorder_level=100),
        Product(name='Metformin 500mg', sku='MET-500', barcode='5901234123460',
                category='Diabetes', manufacturer='Pharma Inc', unit_price=1.50,
                requires_prescription=True, reorder_level=75),
    ]
    
    session.add_all(products)
    session.commit()
    
    # Create batches for products
    for product in products:
        batch = Batch(
            product_id=product.id,
            batch_number=f'BATCH-{product.sku}-001',
            quantity=500,
            purchase_price=product.unit_price * 0.7,
            expiry_date=datetime.utcnow() + timedelta(days=365)
        )
        session.add(batch)
    
    session.commit()
    print("✓ Sample data created")