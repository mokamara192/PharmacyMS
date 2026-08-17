from datetime import datetime, timedelta
from database.connection import db_manager
from database.models import Invoice, Product, Batch, InvoiceItem
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from utils.logger import get_logger
import os

logger = get_logger(__name__)


class ReportGenerator:
    """Generate various pharmacy reports"""
    
    def __init__(self):
        self.session = db_manager.get_session()
    
    def generate_sales_report_pdf(self, start_date, end_date, output_path):
        """Generate PDF sales report"""
        try:
            # Query sales data
            invoices = self.session.query(Invoice).filter(
                Invoice.invoice_date >= start_date,
                Invoice.invoice_date <= end_date,
                Invoice.status == 'completed'
            ).all()
            
            # Create PDF
            doc = SimpleDocTemplate(
                output_path,
                pagesize=letter,
                topMargin=0.5 * 72,
                bottomMargin=0.5 * 72
            )
            
            story = []
            styles = getSampleStyleSheet()
            
            # Title
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                textColor=colors.HexColor('#1f4788'),
                spaceAfter=30,
                alignment=1
            )
            story.append(Paragraph("Sales Report", title_style))
            story.append(Paragraph(
                f"From {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}",
                styles['Normal']
            ))
            story.append(Spacer(1, 12))
            
            # Summary table
            summary_data = [
                ['Metric', 'Value'],
                ['Total Sales', f"${sum(i.total_amount for i in invoices):.2f}"],
                ['Number of Transactions', str(len(invoices))],
                ['Average Transaction', f"${sum(i.total_amount for i in invoices) / len(invoices) if invoices else 0:.2f}"],
                ['Total Items Sold', str(sum(sum(ii.quantity for ii in i.items) for i in invoices))]
            ]
            
            summary_table = Table(summary_data, colWidths=[200, 200])
            summary_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 14),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            story.append(summary_table)
            story.append(Spacer(1, 20))
            
            # Detailed transactions
            story.append(Paragraph("Transactions", styles['Heading2']))
            
            transaction_data = [['Date', 'Invoice #', 'Customer', 'Total', 'Payment']]
            for invoice in invoices:
                transaction_data.append([
                    invoice.invoice_date.strftime('%Y-%m-%d %H:%M'),
                    invoice.invoice_number,
                    invoice.customer.name if invoice.customer else 'Walk-in',
                    f"${invoice.total_amount:.2f}",
                    invoice.payment_method
                ])
            
            if len(transaction_data) > 1:
                transaction_table = Table(transaction_data)
                transaction_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 12),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black),
                    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey])
                ]))
                story.append(transaction_table)
            
            # Build PDF
            doc.build(story)
            logger.info(f"Sales report generated: {output_path}")
            return True
        
        except Exception as e:
            logger.error(f"Error generating sales report: {e}")
            return False
    
    def generate_inventory_report_excel(self, output_path):
        """Generate Excel inventory report"""
        try:
            wb = Workbook()
            ws = wb.active
            ws.title = "Inventory"
            
            # Headers
            headers = ['Product Name', 'SKU', 'Category', 'Unit Price', 'Current Stock',
                      'Reorder Level', 'Stock Value', 'Status']
            ws.append(headers)
            
            # Style headers
            header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
            header_font = Font(bold=True, color="FFFFFF")
            
            for cell in ws[1]:
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal='center')
            
            # Get inventory data
            products = self.session.query(Product).filter_by(is_active=True).all()
            
            for product in products:
                batches = self.session.query(Batch).filter_by(product_id=product.id).all()
                stock = sum(b.quantity - b.quantity_sold - b.quantity_returned for b in batches)
                stock_value = sum((b.quantity - b.quantity_sold) * b.purchase_price for b in batches)
                status = "LOW" if stock <= product.reorder_level else "OK"
                
                ws.append([
                    product.name,
                    product.sku,
                    product.category,
                    product.unit_price,
                    stock,
                    product.reorder_level,
                    stock_value,
                    status
                ])
            
            # Adjust column widths
            for column in ws.columns:
                max_length = 0
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = min(max_length + 2, 50)
                ws.column_dimensions[column[0].column_letter].width = adjusted_width
            
            wb.save(output_path)
            logger.info(f"Inventory report generated: {output_path}")
            return True
        
        except Exception as e:
            logger.error(f"Error generating inventory report: {e}")
            return False
    
    def __del__(self):
        if self.session:
            self.session.close()