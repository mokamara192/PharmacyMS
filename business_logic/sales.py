from datetime import datetime
from database.connection import db_manager
from database.models import Invoice, InvoiceItem, Batch, Customer, Payment, Product
from utils.logger import get_logger
import json

logger = get_logger(__name__)


class SalesManager:
    """Handle sales transactions and billing"""
    
    def __init__(self):
        self.session = db_manager.get_session()
    
    def create_invoice(self, customer_id: int, user_id: int, items: list,
                      discount: float = 0, payment_method: str = 'cash',
                      notes: str = '') -> dict:
        """Create new invoice with items"""
        try:
            # Generate invoice number
            last_invoice = self.session.query(Invoice).order_by(
                Invoice.id.desc()
            ).first()
            invoice_number = f"INV-{datetime.now().strftime('%Y%m%d')}-{(last_invoice.id if last_invoice else 0) + 1:05d}"
            
            # Create invoice
            invoice = Invoice(
                invoice_number=invoice_number,
                customer_id=customer_id,
                user_id=user_id,
                payment_method=payment_method,
                notes=notes
            )
            
            self.session.add(invoice)
            self.session.flush()  # Get invoice ID
            
            # Add items and calculate totals
            subtotal = 0
            tax_rate = self.get_tax_rate()
            
            for item_data in items:
                # Get batch and validate
                batch = self.session.query(Batch).filter_by(
                    id=item_data['batch_id']
                ).first()
                
                if not batch:
                    raise ValueError(f"Batch not found: {item_data['batch_id']}")
                
                # Check stock availability
                available = batch.quantity - batch.quantity_sold - batch.quantity_returned
                if available < item_data['quantity']:
                    raise ValueError(f"Insufficient stock for batch {batch.batch_number}")
                
                # Create invoice item
                unit_price = item_data.get('unit_price', batch.product.unit_price)
                line_total = unit_price * item_data['quantity']
                item_discount = item_data.get('discount', 0)
                
                invoice_item = InvoiceItem(
                    invoice_id=invoice.id,
                    product_id=batch.product_id,
                    batch_id=batch.id,
                    quantity=item_data['quantity'],
                    unit_price=unit_price,
                    discount_amount=item_discount,
                    line_total=line_total - item_discount
                )
                
                self.session.add(invoice_item)
                
                # Update batch quantity sold
                batch.quantity_sold += item_data['quantity']
                
                subtotal += line_total - item_discount
            
            # Calculate totals
            invoice.subtotal = subtotal
            invoice.discount_amount = discount
            invoice.tax_amount = (subtotal - discount) * (tax_rate / 100)
            invoice.total_amount = subtotal - discount + invoice.tax_amount
            
            self.session.commit()
            
            logger.info(f"Invoice created: {invoice_number}")
            
            return {
                'success': True,
                'invoice_id': invoice.id,
                'invoice_number': invoice_number,
                'total': invoice.total_amount
            }
        
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error creating invoice: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def process_payment(self, invoice_id: int, amount: float, 
                       payment_method: str, reference: str = '') -> bool:
        """Record payment for invoice"""
        try:
            invoice = self.session.query(Invoice).filter_by(id=invoice_id).first()
            if not invoice:
                return False
            
            payment = Payment(
                invoice_id=invoice_id,
                amount=amount,
                payment_method=payment_method,
                reference_number=reference
            )
            
            self.session.add(payment)
            
            # Update invoice status
            total_paid = sum(p.amount for p in invoice.payments) + amount
            if total_paid >= invoice.total_amount:
                invoice.payment_status = 'completed'
            else:
                invoice.payment_status = 'pending'
            
            self.session.commit()
            logger.info(f"Payment recorded for invoice {invoice.invoice_number}")
            return True
        
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error processing payment: {e}")
            return False
    
    def return_sale(self, invoice_id: int, items_to_return: list) -> bool:
        """Process sale return"""
        try:
            invoice = self.session.query(Invoice).filter_by(id=invoice_id).first()
            if not invoice:
                return False
            
            # Update batch quantities
            for item in items_to_return:
                invoice_item = self.session.query(InvoiceItem).filter_by(
                    id=item['invoice_item_id']
                ).first()
                
                if invoice_item:
                    batch = invoice_item.batch
                    batch.quantity_sold -= item['quantity']
                    batch.quantity += item['quantity']
            
            invoice.is_returned = True
            invoice.return_date = datetime.utcnow()
            invoice.status = 'returned'
            
            self.session.commit()
            logger.info(f"Return processed for invoice {invoice.invoice_number}")
            return True
        
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error processing return: {e}")
            return False
    
    def get_daily_sales(self, date=None) -> dict:
        """Get daily sales statistics"""
        if not date:
            date = datetime.now()
        
        try:
            start_time = datetime(date.year, date.month, date.day, 0, 0, 0)
            end_time = datetime(date.year, date.month, date.day, 23, 59, 59)
            
            invoices = self.session.query(Invoice).filter(
                Invoice.invoice_date >= start_time,
                Invoice.invoice_date <= end_time,
                Invoice.status == 'completed'
            ).all()
            
            return {
                'total_sales': sum(i.total_amount for i in invoices),
                'number_of_transactions': len(invoices),
                'average_transaction': sum(i.total_amount for i in invoices) / len(invoices) if invoices else 0,
                'total_items_sold': sum(sum(ii.quantity for ii in i.items) for i in invoices)
            }
        except Exception as e:
            logger.error(f"Error getting daily sales: {e}")
            return {}
    
    def get_tax_rate(self) -> float:
        """Get current tax rate from settings"""
        from database.models import SystemSetting
        try:
            setting = self.session.query(SystemSetting).filter_by(
                key='tax_rate'
            ).first()
            return float(setting.value) if setting else 10.0
        except:
            return 10.0
    
    def __del__(self):
        if self.session:
            self.session.close()