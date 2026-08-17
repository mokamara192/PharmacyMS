from datetime import datetime, timedelta
from database.connection import db_manager
from database.models import Product, Batch, Invoice, InvoiceItem
from utils.logger import get_logger
import json

logger = get_logger(__name__)


class InventoryManager:
    """Handle all inventory-related operations"""
    
    def __init__(self):
        self.session = db_manager.get_session()
    
    def get_stock_level(self, product_id: int) -> int:
        """Get current stock level for a product"""
        try:
            batches = self.session.query(Batch).filter_by(product_id=product_id).all()
            total_stock = sum(b.quantity - b.quantity_sold - b.quantity_returned for b in batches)
            return max(0, total_stock)
        except Exception as e:
            logger.error(f"Error getting stock level: {e}")
            return 0
    
    def get_low_stock_products(self, threshold: int = 10) -> list:
        """Get products below minimum stock level"""
        try:
            products = self.session.query(Product).filter(Product.is_active == True).all()
            low_stock_items = []
            
            for product in products:
                current_stock = self.get_stock_level(product.id)
                if current_stock <= threshold:
                    low_stock_items.append({
                        'product_id': product.id,
                        'product_name': product.name,
                        'sku': product.sku,
                        'current_stock': current_stock,
                        'reorder_level': product.reorder_level
                    })
            
            return low_stock_items
        except Exception as e:
            logger.error(f"Error getting low stock products: {e}")
            return []
    
    def get_expiry_alerts(self, days_ahead: int = 30) -> list:
        """Get products expiring soon"""
        try:
            cutoff_date = datetime.utcnow() + timedelta(days=days_ahead)
            
            expiring_batches = self.session.query(Batch).filter(
                Batch.expiry_date <= cutoff_date,
                Batch.is_expired == False,
                Batch.quantity > Batch.quantity_sold
            ).all()
            
            alerts = []
            for batch in expiring_batches:
                product = batch.product
                days_remaining = (batch.expiry_date - datetime.utcnow()).days
                
                alerts.append({
                    'product_name': product.name,
                    'batch_number': batch.batch_number,
                    'expiry_date': batch.expiry_date,
                    'days_remaining': days_remaining,
                    'quantity_available': batch.quantity - batch.quantity_sold,
                    'urgency': 'critical' if days_remaining <= 7 else 'warning'
                })
            
            return sorted(alerts, key=lambda x: x['expiry_date'])
        except Exception as e:
            logger.error(f"Error getting expiry alerts: {e}")
            return []
    
    def add_product(self, product_data: dict) -> bool:
        """Add new product to inventory"""
        try:
            product = Product(**product_data)
            self.session.add(product)
            self.session.commit()
            logger.info(f"Product added: {product.name}")
            return True
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error adding product: {e}")
            return False
    
    def update_product(self, product_id: int, product_data: dict) -> bool:
        """Update product information"""
        try:
            product = self.session.query(Product).filter_by(id=product_id).first()
            if not product:
                return False
            
            for key, value in product_data.items():
                setattr(product, key, value)
            
            product.updated_at = datetime.utcnow()
            self.session.commit()
            logger.info(f"Product updated: {product.name}")
            return True
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error updating product: {e}")
            return False
    
    def add_batch(self, batch_data: dict) -> bool:
        """Add new batch of product"""
        try:
            batch = Batch(**batch_data)
            self.session.add(batch)
            self.session.commit()
            logger.info(f"Batch added: {batch.batch_number}")
            return True
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error adding batch: {e}")
            return False
    
    def adjust_stock(self, product_id: int, batch_id: int, quantity_change: int, 
                    reason: str) -> bool:
        """Adjust stock for a batch (damage, loss, adjustment)"""
        try:
            batch = self.session.query(Batch).filter_by(
                id=batch_id, product_id=product_id
            ).first()
            
            if not batch:
                return False
            
            # Validate adjustment
            available = batch.quantity - batch.quantity_sold - batch.quantity_returned
            if quantity_change > 0 and available < quantity_change:
                logger.warning(f"Insufficient stock for adjustment")
                return False
            
            if quantity_change > 0:
                batch.quantity_returned += quantity_change
            else:
                batch.quantity += abs(quantity_change)
            
            self.session.commit()
            logger.info(f"Stock adjusted for batch {batch.batch_number}: {quantity_change} ({reason})")
            return True
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error adjusting stock: {e}")
            return False
    
    def get_inventory_report(self) -> list:
        """Get comprehensive inventory report"""
        try:
            products = self.session.query(Product).filter_by(is_active=True).all()
            report = []
            
            for product in products:
                stock_level = self.get_stock_level(product.id)
                batches = self.session.query(Batch).filter_by(product_id=product.id).all()
                
                total_value = sum(
                    (b.quantity - b.quantity_sold) * b.purchase_price 
                    for b in batches
                )
                
                report.append({
                    'product_name': product.name,
                    'sku': product.sku,
                    'category': product.category,
                    'current_stock': stock_level,
                    'unit_price': product.unit_price,
                    'stock_value': total_value,
                    'reorder_level': product.reorder_level,
                    'status': 'OK' if stock_level > product.reorder_level else 'LOW'
                })
            
            return report
        except Exception as e:
            logger.error(f"Error generating inventory report: {e}")
            return []
    
    def __del__(self):
        """Close session on cleanup"""
        if self.session:
            self.session.close()