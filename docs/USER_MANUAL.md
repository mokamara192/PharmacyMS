# User Manual

## Introduction

Welcome to the Pharmacy Management System (PMS) - a comprehensive desktop application for managing all aspects of pharmacy operations. This manual provides step-by-step instructions for using the system effectively.

## Getting Started

### Login

1. Launch the application
2. Enter your username and password
3. Click "Login" or press Enter

Default admin credentials:
- Username: `admin`
- Password: `admin123`

### Main Interface

The application features a sidebar navigation menu with the following sections:
- **Dashboard**: Overview of key metrics and alerts
- **Inventory**: Manage products, batches, and stock levels
- **Sales/POS**: Process sales transactions and generate receipts
- **Customers**: Manage customer/patient records
- **Prescriptions**: Handle medical prescriptions
- **Suppliers**: Manage vendor information
- **Reports**: Generate sales, inventory, and financial reports
- **Settings**: Configure application preferences

## Core Features

### Inventory Management

#### Adding Products
1. Navigate to **Inventory** → **+ Add Product**
2. Fill in product details (name, SKU, barcode, category, etc.)
3. Click "Save"

#### Managing Batches
1. Select a product from the inventory list
2. Click "Edit" → "Batches" tab
3. Add new batch with quantity, purchase price, and expiry date

#### Stock Alerts
- **Low Stock**: Products below reorder level show "LOW" status
- **Expiry Alerts**: Products expiring within 30 days show warning indicators

### Sales & POS

#### Processing Sales
1. Navigate to **Sales/POS**
2. Search for products or scan barcodes
3. Add items to cart with quantities
4. Select customer (or "Walk-in")
5. Choose payment method and process transaction
6. Print or email receipt

#### Returns
1. Navigate to **Sales/POS** → **Returns**
2. Search for original invoice
3. Select items to return
4. Process return transaction

### Customer Management

#### Adding Customers
1. Navigate to **Customers** → **+ Add Customer**
2. Enter personal information, contact details, and medical history
3. Save customer record

#### Customer Profiles
- View purchase history and total spending
- Track allergies and chronic conditions
- Manage insurance information
- View credit limits and usage

### Prescription Management

#### Creating Prescriptions
1. Navigate to **Prescriptions** → **+ Add Prescription**
2. Enter patient information and doctor details
3. Add prescription items with dosage and duration
4. Set expiry date and refill information

#### Prescription Verification
- System checks for required prescriptions before dispensing
- Alerts for controlled substances
- Integration with customer medical history

## Reporting

### Available Reports
- **Sales Reports**: Daily, weekly, monthly sales summaries
- **Inventory Reports**: Current stock levels, value, and turnover
- **Customer Reports**: Purchase history and demographics
- **Prescription Reports**: Filled prescriptions and compliance
- **Financial Reports**: Revenue, expenses, and profit margins

### Generating Reports
1. Navigate to **Reports**
2. Select report type and date range
3. Choose export format (PDF or Excel)
4. Click "Generate Report"

## System Administration

### Backup & Restore
- **Auto Backup**: Runs daily at 10:00 PM by default
- **Manual Backup**: Go to **Settings** → **Backup** → **Create Backup**
- **Restore**: Go to **Settings** → **Backup** → **Restore**

### User Management
- Create additional users with different roles (admin, pharmacist, cashier, manager)
- Set permissions based on user roles
- Enable/disable user accounts

## Support & Resources

For technical support, please contact:
- Email: support@pharmacyms.local
- Phone: +1-555-0100

Documentation resources:
- [Developer Guide](DEVELOPER_GUIDE.md)
- [API Reference](API_REFERENCE.md)

© 2026 Pharmacy Management System. All rights reserved.