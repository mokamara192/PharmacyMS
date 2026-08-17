from database.connection import db_manager
from database.models import Customer, Invoice
from utils.logger import get_logger

logger = get_logger(__name__)


class CustomerManager:
    """Handle customer-related operations"""
    
    def __init__(self):
        self.session = db_manager.get_session()
    
    def add_customer(self, customer_data: dict) -> bool:
        """Add new customer"""
        try:
            customer = Customer(**customer_data)
            self.session.add(customer)
            self.session.commit()
            logger.info(f"Customer added: {customer.name}")
            return True
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error adding customer: {e}")
            return False
    
    def update_customer(self, customer_id: int, customer_data: dict) -> bool:
        """Update customer information"""
        try:
            customer = self.session.query(Customer).filter_by(id=customer_id).first()
            if not customer:
                return False
            
            for key, value in customer_data.items():
                if hasattr(customer, key):
                    setattr(customer, key, value)
            
            self.session.commit()
            logger.info(f"Customer updated: {customer.name}")
            return True
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error updating customer: {e}")
            return False
    
    def get_customer(self, customer_id: int) -> dict:
        """Get customer details"""
        try:
            customer = self.session.query(Customer).filter_by(id=customer_id).first()
            if not customer:
                return None
            
            invoices = self.session.query(Invoice).filter_by(customer_id=customer_id).all()
            total_spent = sum(i.total_amount for i in invoices)
            
            return {
                'id': customer.id,
                'name': customer.name,
                'phone': customer.phone,
                'email': customer.email,
                'allergies': customer.allergies,
                'total_purchases': len(invoices),
                'total_spent': total_spent,
                'last_purchase': customer.last_purchase
            }
        except Exception as e:
            logger.error(f"Error getting customer: {e}")
            return None
    
    def __del__(self):
        """Close session on cleanup"""
        if self.session:
            self.session.close()