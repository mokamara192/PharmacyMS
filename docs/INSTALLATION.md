# Installation Guide

## Prerequisites

- Python 3.9 or higher
- pip package manager

## Installation Steps

### 1. Clone the repository

```bash
# Clone the Pharmacy Management System repository
git clone https://github.com/your-username/pharmacy-ms.git
cd pharmacy-ms
```

### 2. Create and activate virtual environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate.bat
# macOS/Linux:
source venv/bin/activate
```

### 3. Install dependencies

```bash
# Install required packages
pip install -r requirements.txt
```

### 4. Run the application

```bash
# Navigate to the PharmacyMS directory
cd PharmacyMS

# Run the application
python main.py
```

## Database Setup

The application automatically creates and initializes the SQLite database on first run with:
- Default admin user (username: `admin`, password: `admin123`)
- Sample product data
- System configuration settings

## Configuration

All configuration is managed in `config.py`. Key settings include:
- `DATABASE_PATH`: Path to SQLite database file
- `BACKUP_DIR`: Directory for database backups
- `LOG_DIR`: Directory for application logs
- `AUTO_BACKUP_ENABLED`: Enable/disable automatic daily backups
- `EXPIRY_WARNING_DAYS`: Days before expiry to show warnings
- `LOW_STOCK_THRESHOLD`: Minimum stock level for alerts

## Troubleshooting

### Common Issues

**ModuleNotFoundError**: If you get errors about missing modules, ensure you've installed all dependencies:
```bash
pip install -r requirements.txt
```

**Database Connection Errors**: Ensure the `resources` directory exists and has write permissions.

**GUI Not Displaying**: Make sure PySide6 is properly installed and your system has GUI support.

## Support

For additional support, contact the development team at support@pharmacyms.local.