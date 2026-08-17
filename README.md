# Pharmacy Management System

A complete, standalone desktop application for pharmacy management built with PySide6, SQLite, and SQLAlchemy.

## Features

- **Inventory Management**: Track products, batches, stock levels, and expiry dates
- **Sales & POS**: Process sales transactions, generate receipts, handle returns
- **Customer Management**: Maintain patient records, medical history, and insurance information
- **Prescription Management**: Handle medical prescriptions with verification and compliance
- **Supplier Management**: Track vendors, purchase orders, and delivery performance
- **Reporting**: Generate comprehensive sales, inventory, and financial reports
- **Security**: Role-based access control, password hashing, data encryption
- **Backup & Restore**: Automatic daily backups and manual restore functionality

## Technology Stack

- **Frontend**: PySide6 6.6.1 (Desktop GUI)
- **Database**: SQLite3 (Local file-based)
- **ORM**: SQLAlchemy 2.0.23
- **Reporting**: ReportLab 4.0.7 (PDF), openpyxl 3.1.2 (Excel)
- **Security**: cryptography 41.0.7, bcrypt 4.1.1
- **Barcode**: python-barcode 0.15.1, pyzbar 0.1.9
- **Utilities**: Pillow 10.1.0, python-dateutil 2.8.2
- **Packaging**: PyInstaller 6.1.0

## Installation

1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Run the application: `python main.py`

## Getting Started

- Default admin credentials: username `admin`, password `admin123`
- The application automatically creates and initializes the database on first run
- All configuration is managed in `config.py`

## Documentation

- [Installation Guide](docs/INSTALLATION.md)
- [User Manual](docs/USER_MANUAL.md)
- [Developer Guide](docs/DEVELOPER_GUIDE.md)
- [API Reference](docs/API_REFERENCE.md)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contact

For support or questions, contact: support@pharmacyms.local

© 2026 Pharmacy Management System. All rights reserved.