from sqlalchemy import create_engine, Column, String, Integer, Float, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
from enum import Enum

Base = declarative_base()

# ==================== USER MANAGEMENT ====================
class User(Base):
    """User authentication and access control"""
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    first_name = Column(String(100))
    last_name = Column(String(100))
    email = Column(String(100), unique=True)
    phone = Column(String(20))
    role = Column(String(20), nullable=False)  # admin, pharmacist, cashier, manager
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_login = Column(DateTime)
    
    # Relationships
    invoices = relationship('Invoice', back_populates='user')
    audit_logs = relationship('AuditLog', back_populates='user')
    
    def __repr__(self):
        return f"<User {self.username}>"

# ==================== PRODUCT & INVENTORY ====================
class Product(Base):
    """Pharmacy products/medicines"""
    __tablename__ = 'products'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False, index=True)
    sku = Column(String(50), unique=True, nullable=False, index=True)
    barcode = Column(String(100), unique=True, index=True)
    category = Column(String(100), index=True)  # Antibiotics, Painkillers, etc.
    manufacturer = Column(String(150))
    description = Column(Text)
    unit_price = Column(Float, nullable=False)
    is_active = Column(Boolean, default=True)
    requires_prescription = Column(Boolean, default=False)
    is_controlled_substance = Column(Boolean, default=False)
    storage_location = Column(String(100))  # Shelf location
    reorder_level = Column(Integer, default=10)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    batches = relationship('Batch', back_populates='product', cascade='all, delete-orphan')
    invoice_items = relationship('InvoiceItem', back_populates='product')
    
    def __repr__(self):
        return f"<Product {self.name}>"

class Batch(Base):
    """Product batches/lots with expiry tracking"""
    __tablename__ = 'batches'
    
    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False, index=True)
    batch_number = Column(String(50), nullable=False)
    quantity = Column(Integer, nullable=False, default=0)
    quantity_sold = Column(Integer, default=0)
    quantity_returned = Column(Integer, default=0)
    purchase_price = Column(Float, nullable=False)
    received_date = Column(DateTime, default=datetime.utcnow)
    expiry_date = Column(DateTime, nullable=False)
    is_expired = Column(Boolean, default=False)
    notes = Column(Text)
    
    # Relationships
    product = relationship('Product', back_populates='batches')
    invoice_items = relationship('InvoiceItem', back_populates='batch')
    
    def days_until_expiry(self):
        """Calculate days until expiry"""
        from datetime import datetime
        delta = self.expiry_date - datetime.utcnow()
        return delta.days
    
    def __repr__(self):
        return f"<Batch {self.batch_number}>"

# ==================== CUSTOMER MANAGEMENT ====================
class Customer(Base):
    """Customer/Patient records"""
    __tablename__ = 'customers'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(150), nullable=False, index=True)
    phone = Column(String(20), index=True)
    email = Column(String(100), unique=True)
    date_of_birth = Column(DateTime)
    gender = Column(String(10))  # M, F, Other
    address = Column(Text)
    city = Column(String(100))
    state = Column(String(100))
    postal_code = Column(String(20))
    
    # Medical Information
    allergies = Column(Text)  # CSV format or JSON
    chronic_conditions = Column(Text)  # Diabetes, Hypertension, etc.
    emergency_contact = Column(String(150))
    emergency_phone = Column(String(20))
    
    # Insurance & Credit
    insurance_provider = Column(String(100))
    insurance_id = Column(String(50))
    insurance_group = Column(String(50))
    credit_limit = Column(Float, default=0)
    credit_used = Column(Float, default=0)
    
    # Status & Tracking
    customer_type = Column(String(50), default='retail')  # retail, insurance, corporate
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_purchase = Column(DateTime)
    
    # Relationships
    invoices = relationship('Invoice', back_populates='customer')
    prescriptions = relationship('Prescription', back_populates='customer')
    
    def __repr__(self):
        return f"<Customer {self.name}>"

# ==================== PRESCRIPTION MANAGEMENT ====================
class Prescription(Base):
    """Medical prescriptions"""
    __tablename__ = 'prescriptions'
    
    id = Column(Integer, primary_key=True)
    prescription_number = Column(String(50), unique=True, nullable=False, index=True)
    customer_id = Column(Integer, ForeignKey('customers.id'), nullable=False, index=True)
    doctor_name = Column(String(150), nullable=False)
    doctor_license = Column(String(50))
    prescription_date = Column(DateTime, default=datetime.utcnow)
    expiry_date = Column(DateTime, nullable=False)
    status = Column(String(20), default='pending')  # pending, filled, expired, cancelled
    
    # Prescription Details
    diagnosis = Column(Text)
    special_instructions = Column(Text)
    is_refillable = Column(Boolean, default=False)
    refills_remaining = Column(Integer, default=0)
    
    # Tracking
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    filled_by_user_id = Column(Integer, ForeignKey('users.id'))
    
    # Relationships
    customer = relationship('Customer', back_populates='prescriptions')
    items = relationship('PrescriptionItem', back_populates='prescription', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f"<Prescription {self.prescription_number}>"

class PrescriptionItem(Base):
    """Individual items in a prescription"""
    __tablename__ = 'prescription_items'
    
    id = Column(Integer, primary_key=True)
    prescription_id = Column(Integer, ForeignKey('prescriptions.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    quantity = Column(Integer, nullable=False)
    dosage = Column(String(100))  # e.g., "500mg twice daily"
    duration = Column(String(100))  # e.g., "7 days"
    special_instructions = Column(Text)
    
    # Relationships
    prescription = relationship('Prescription', back_populates='items')
    
    def __repr__(self):
        return f"<PrescriptionItem>"

# ==================== SALES & INVOICING ====================
class Invoice(Base):
    """Sales invoices/receipts"""
    __tablename__ = 'invoices'
    
    id = Column(Integer, primary_key=True)
    invoice_number = Column(String(50), unique=True, nullable=False, index=True)
    customer_id = Column(Integer, ForeignKey('customers.id'), index=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False, index=True)
    
    # Transaction Details
    invoice_date = Column(DateTime, default=datetime.utcnow, index=True)
    subtotal = Column(Float, default=0)
    discount_amount = Column(Float, default=0)
    discount_percentage = Column(Float, default=0)
    tax_amount = Column(Float, default=0)
    total_amount = Column(Float, nullable=False)
    
    # Payment Information
    payment_method = Column(String(50))  # Cash, Card, Check, Credit
    payment_status = Column(String(20), default='pending')  # pending, completed, failed
    notes = Column(Text)
    
    # Status
    status = Column(String(20), default='completed')  # completed, pending, cancelled, returned
    is_returned = Column(Boolean, default=False)
    return_date = Column(DateTime)
    
    # Tracking
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    customer = relationship('Customer', back_populates='invoices')
    user = relationship('User', back_populates='invoices')
    items = relationship('InvoiceItem', back_populates='invoice', cascade='all, delete-orphan')
    payments = relationship('Payment', back_populates='invoice', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f"<Invoice {self.invoice_number}>"

class InvoiceItem(Base):
    """Individual items in an invoice"""
    __tablename__ = 'invoice_items'
    
    id = Column(Integer, primary_key=True)
    invoice_id = Column(Integer, ForeignKey('invoices.id'), nullable=False, index=True)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    batch_id = Column(Integer, ForeignKey('batches.id'), nullable=False)
    
    # Item Details
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    discount_amount = Column(Float, default=0)
    discount_percentage = Column(Float, default=0)
    tax_amount = Column(Float, default=0)
    line_total = Column(Float, nullable=False)
    
    # Tracking
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    invoice = relationship('Invoice', back_populates='items')
    product = relationship('Product', back_populates='invoice_items')
    batch = relationship('Batch', back_populates='invoice_items')
    
    def __repr__(self):
        return f"<InvoiceItem>"

class Payment(Base):
    """Payment records for invoices"""
    __tablename__ = 'payments'
    
    id = Column(Integer, primary_key=True)
    invoice_id = Column(Integer, ForeignKey('invoices.id'), nullable=False, index=True)
    amount = Column(Float, nullable=False)
    payment_method = Column(String(50), nullable=False)
    payment_date = Column(DateTime, default=datetime.utcnow)
    reference_number = Column(String(100))  # Check no., card ref, etc.
    notes = Column(Text)
    
    # Relationships
    invoice = relationship('Invoice', back_populates='payments')
    
    def __repr__(self):
        return f"<Payment>"

# ==================== SUPPLIER MANAGEMENT ====================
class Supplier(Base):
    """Supplier/Vendor information"""
    __tablename__ = 'suppliers'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False, unique=True, index=True)
    contact_person = Column(String(150))
    email = Column(String(100))
    phone = Column(String(20), nullable=False)
    address = Column(Text)
    city = Column(String(100))
    state = Column(String(100))
    postal_code = Column(String(20))
    
    # Business Details
    supplier_code = Column(String(50), unique=True)
    payment_terms = Column(String(100))  # Net 30, Net 60, etc.
    tax_id = Column(String(50))
    bank_account = Column(String(50))
    
    # Quality & Rating
    quality_rating = Column(Float, default=5.0)
    delivery_rating = Column(Float, default=5.0)
    
    # Status
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    purchase_orders = relationship('PurchaseOrder', back_populates='supplier')
    
    def __repr__(self):
        return f"<Supplier {self.name}>"

class PurchaseOrder(Base):
    """Purchase orders from suppliers"""
    __tablename__ = 'purchase_orders'
    
    id = Column(Integer, primary_key=True)
    po_number = Column(String(50), unique=True, nullable=False, index=True)
    supplier_id = Column(Integer, ForeignKey('suppliers.id'), nullable=False, index=True)
    
    # Order Details
    po_date = Column(DateTime, default=datetime.utcnow)
    expected_delivery = Column(DateTime)
    actual_delivery = Column(DateTime)
    
    # Financial
    subtotal = Column(Float, default=0)
    tax = Column(Float, default=0)
    shipping = Column(Float, default=0)
    total = Column(Float, nullable=False)
    
    # Status
    status = Column(String(20), default='pending')  # pending, confirmed, shipped, received, cancelled
    
    # Tracking
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    supplier = relationship('Supplier', back_populates='purchase_orders')
    items = relationship('PurchaseOrderItem', back_populates='purchase_order', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f"<PurchaseOrder {self.po_number}>"

class PurchaseOrderItem(Base):
    """Individual items in a purchase order"""
    __tablename__ = 'purchase_order_items'
    
    id = Column(Integer, primary_key=True)
    purchase_order_id = Column(Integer, ForeignKey('purchase_orders.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    
    # Item Details
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    line_total = Column(Float, nullable=False)
    
    # Relationships
    purchase_order = relationship('PurchaseOrder', back_populates='items')
    
    def __repr__(self):
        return f"<PurchaseOrderItem>"

# ==================== AUDIT & LOGGING ====================
class AuditLog(Base):
    """System audit log for compliance"""
    __tablename__ = 'audit_logs'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), index=True)
    action = Column(String(200), nullable=False, index=True)
    entity_type = Column(String(50))  # Product, Invoice, Customer, etc.
    entity_id = Column(Integer)
    details = Column(Text)  # JSON format for detailed info
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    ip_address = Column(String(45))
    
    # Relationships
    user = relationship('User', back_populates='audit_logs')
    
    def __repr__(self):
        return f"<AuditLog>"

class BackupLog(Base):
    """Track backup operations"""
    __tablename__ = 'backup_logs'
    
    id = Column(Integer, primary_key=True)
    backup_file = Column(String(255), nullable=False)
    backup_timestamp = Column(DateTime, default=datetime.utcnow)
    file_size_bytes = Column(Integer)
    status = Column(String(20))  # success, failed
    error_message = Column(Text)
    
    def __repr__(self):
        return f"<BackupLog>"

# ==================== SYSTEM SETTINGS ====================
class SystemSetting(Base):
    """Application configuration settings"""
    __tablename__ = 'system_settings'
    
    id = Column(Integer, primary_key=True)
    key = Column(String(100), unique=True, nullable=False)
    value = Column(Text)
    data_type = Column(String(20))  # string, integer, boolean, float
    description = Column(Text)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<SystemSetting {self.key}>"