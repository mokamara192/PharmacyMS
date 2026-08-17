# API Reference

## Database Models

### User Model

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Primary key |
| username | String(50) | Unique username |
| password_hash | String(255) | BCrypt hash of password |
| first_name | String(100) | User's first name |
| last_name | String(100) | User's last name |
| email | String(100) | User's email address |
| phone | String(20) | User's phone number |
| role | String(20) | User role (admin, pharmacist, cashier, manager) |
| is_active | Boolean | Whether user account is active |
| created_at | DateTime | Timestamp of creation |
| updated_at | DateTime | Timestamp of last update |
| last_login | DateTime | Timestamp of last login |

### Product Model

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Primary key |
| name | String(200) | Product/medicine name |
| sku | String(50) | Stock Keeping Unit |
| barcode | String(100) | Barcode/UPC |
| category | String(100) | Category (Antibiotics, Painkillers, etc.) |
| manufacturer | String(150) | Manufacturer name |
| description | Text | Product description |
| unit_price | Float | Selling price per unit |
| is_active | Boolean | Whether product is active |
| requires_prescription | Boolean | Whether prescription required |
| is_controlled_substance | Boolean | Whether controlled substance |
| storage_location | String(100) | Shelf location |
| reorder_level | Integer | Minimum stock level for alerts |
| created_at | DateTime | Timestamp of creation |
| updated_at | DateTime | Timestamp of last update |

### Batch Model

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Primary key |
| product_id | Integer | Foreign key to Product |
| batch_number | String(50) | Batch/Lot number |
| quantity | Integer | Initial quantity |
| quantity_sold | Integer | Quantity sold |
| quantity_returned | Integer | Quantity returned |
| purchase_price | Float | Purchase price per unit |
| received_date | DateTime | Date received |
| expiry_date | DateTime | Expiry date |
| is_expired | Boolean | Whether batch is expired |
| notes | Text | Additional notes |

### Customer Model

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Primary key |
| name | String(150) | Customer/patient name |
| phone | String(20) | Phone number |
| email | String(100) | Email address |
| date_of_birth | DateTime | Date of birth |
| gender | String(10) | Gender (M, F, Other) |
| address | Text | Physical address |
| city | String(100) | City |
| state | String(100) | State |
| postal_code | String(20) | Postal code |
| allergies | Text | Allergies (CSV or JSON) |
| chronic_conditions | Text | Chronic conditions |
| emergency_contact | String(150) | Emergency contact name |
| emergency_phone | String(20) | Emergency phone number |
| insurance_provider | String(100) | Insurance provider |
| insurance_id | String(50) | Insurance ID |
| insurance_group | String(50) | Insurance group |
| credit_limit | Float | Credit limit |
| credit_used | Float | Credit used |
| customer_type | String(50) | Customer type (retail, insurance, corporate) |
| is_active | Boolean | Whether customer is active |
| created_at | DateTime | Timestamp of creation |
| updated_at | DateTime | Timestamp of last update |
| last_purchase | DateTime | Timestamp of last purchase |

## Business Logic Classes

### InventoryManager

#### Methods

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `get_stock_level(product_id)` | `product_id: int` | `int` | Get current stock level for a product |
| `get_low_stock_products(threshold=10)` | `threshold: int` | `list` | Get products below minimum stock level |
| `get_expiry_alerts(days_ahead=30)` | `days_ahead: int` | `list` | Get products expiring soon |
| `add_product(product_data)` | `product_data: dict` | `bool` | Add new product to inventory |
| `update_product(product_id, product_data)` | `product_id: int`, `product_data: dict` | `bool` | Update product information |
| `add_batch(batch_data)` | `batch_data: dict` | `bool` | Add new batch of product |
| `adjust_stock(product_id, batch_id, quantity_change, reason)` | `product_id: int`, `batch_id: int`, `quantity_change: int`, `reason: str` | `bool` | Adjust stock for a batch |
| `get_inventory_report()` | None | `list` | Get comprehensive inventory report |

### SalesManager

#### Methods

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `create_invoice(customer_id, user_id, items, discount=0, payment_method='cash', notes='')` | `customer_id: int`, `user_id: int`, `items: list`, `discount: float`, `payment_method: str`, `notes: str` | `dict` | Create new invoice with items |
| `process_payment(invoice_id, amount, payment_method, reference='')` | `invoice_id: int`, `amount: float`, `payment_method: str`, `reference: str` | `bool` | Record payment for invoice |
| `return_sale(invoice_id, items_to_return)` | `invoice_id: int`, `items_to_return: list` | `bool` | Process sale return |
| `get_daily_sales(date=None)` | `date: datetime` | `dict` | Get daily sales statistics |
| `get_tax_rate()` | None | `float` | Get current tax rate from settings |

### CustomerManager

#### Methods

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `add_customer(customer_data)` | `customer_data: dict` | `bool` | Add new customer |
| `update_customer(customer_id, customer_data)` | `customer_id: int`, `customer_data: dict` | `bool` | Update customer information |
| `get_customer(customer_id)` | `customer_id: int` | `dict` | Get customer details |

## Utility Functions

### Encryption Utilities

| Function | Parameters | Returns | Description |
|----------|------------|---------|-------------|
| `hash_password(password)` | `password: str` | `str` | Hash password using bcrypt |
| `verify_password(password, password_hash)` | `password: str`, `password_hash: str` | `bool` | Verify password against hash |
| `encrypt_data(data)` | `data: str` | `str` | Encrypt sensitive data |
| `decrypt_data(encrypted_data)` | `encrypted_data: str` | `str` | Decrypt encrypted data |

### Backup Utilities

| Function | Parameters | Returns | Description |
|----------|------------|---------|-------------|
| `create_backup(compress=True)` | `compress: bool` | `dict` | Create database backup |
| `restore_backup(backup_file)` | `backup_file: str` | `dict` | Restore database from backup |
| `list_backups()` | None | `list` | List available backups |

## Configuration Settings

### config.py

| Setting | Type | Default | Description |
|---------|------|---------|-------------|
| `DATABASE_PATH` | string | `resources/pharmacy.db` | Path to SQLite database file |
| `BACKUP_DIR` | string | `resources/backups` | Directory for database backups |
| `EXPORT_DIR` | string | `resources/exports` | Directory for PDF/Excel exports |
| `LOG_DIR` | string | `resources/logs` | Directory for application logs |
| `APP_NAME` | string | `Pharmacy Management System` | Application name |
| `APP_VERSION` | string | `1.0.0` | Application version |
| `AUTO_BACKUP_ENABLED` | boolean | `True` | Enable automatic daily backups |
| `AUTO_BACKUP_TIME` | string | `22:00` | Time for automatic backup (HH:MM) |
| `EXPIRY_WARNING_DAYS` | integer | `30` | Days before expiry to show warnings |
| `LOW_STOCK_THRESHOLD` | integer | `10` | Minimum stock level for alerts |
| `PASSWORD_MIN_LENGTH` | integer | `6` | Minimum password length |
| `SESSION_TIMEOUT_MINUTES` | integer | `30` | Session timeout in minutes |

## Error Handling

### Common Error Codes

| Code | Message | Description |
|------|---------|-------------|
| `400` | Bad Request | Invalid request parameters |
| `401` | Unauthorized | Authentication failed |
| `403` | Forbidden | Insufficient permissions |
| `404` | Not Found | Resource not found |
| `409` | Conflict | Data conflict (e.g., duplicate SKU) |
| `500` | Internal Server Error | Unexpected server error |

## Security Considerations

- **Password Storage**: Passwords are hashed using bcrypt with salt
- **Data Encryption**: Sensitive data is encrypted using Fernet encryption
- **SQL Injection Prevention**: All database operations use SQLAlchemy ORM (parameterized queries)
- **Input Validation**: All user inputs are validated before processing
- **Session Management**: User sessions timeout after 30 minutes of inactivity
- **Audit Logging**: All critical actions are logged in audit trail
- **File Permissions**: Database and configuration files have restricted permissions

© 2026 Pharmacy Management System. All rights reserved.