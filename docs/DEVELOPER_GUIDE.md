# Developer Guide

## Project Structure

The Pharmacy Management System follows a modular architecture with clear separation of concerns:

```
PharmacyMS/
├── main.py                          # Application entry point
├── config.py                        # Configuration & constants
├── requirements.txt                 # Dependencies
├── setup.py                         # Packaging setup
│
├── database/                          # Database layer
│   ├── __init__.py
│   ├── models.py                   # SQLAlchemy ORM models
│   ├── connection.py               # Database connection management
│   ├── init_db.py                  # Database initialization
│   └── sample_data.py              # Sample data for testing
│
├── ui/                              # Presentation layer
│   ├── __init__.py
│   ├── main_window.py              # Main application window
│   ├── widgets.py                  # Reusable UI components
│   ├── styles.py                   # QSS stylesheets
│   │
│   ├── modules/                    # Feature modules
│   │   ├── __init__.py
│   │   ├── login.py                # Login/Authentication UI
│   │   ├── dashboard.py            # Dashboard/Home screen
│   │   ├── inventory.py            # Inventory management UI
│   │   ├── sales_pos.py            # POS/Sales interface
│   │   ├── customers.py            # Customer management UI
│   │   ├── prescriptions.py        # Prescription management UI
│   │   ├── suppliers.py            # Supplier management UI
│   │   ├── reports.py              # Reports & Analytics UI
│   │   ├── settings.py             # Application settings
│   │   └── audit_logs.py           # Audit log viewer
│   │
│   └── dialogs/                    # Dialog windows
│       ├── __init__.py
│       ├── product_dialog.py       # Add/Edit product
│       ├── sale_dialog.py          # Process sale dialog
│       ├── customer_dialog.py      # Add/Edit customer
│       ├── invoice_dialog.py       # Invoice details
│       ├── prescription_dialog.py  # Add/Edit prescription
│       └── backup_dialog.py        # Backup/Restore dialog
│
├── business_logic/                # Business logic layer
│   ├── __init__.py
│   ├── inventory.py                # Inventory operations
│   ├── sales.py                    # Sales transactions
│   ├── billing.py                  # Invoice & billing logic
│   ├── customers.py                # Customer operations
│   ├── prescriptions.py            # Prescription logic
│   ├── suppliers.py                # Supplier operations
│   ├── reports.py                  # Report generation
│   └── validators.py               # Input validation
│
├── utils/                           # Utility functions
│   ├── __init__.py
│   ├── encryption.py               # Data encryption/decryption
│   ├── backup.py                   # Backup & restore operations
│   ├── barcode.py                  # Barcode generation & scanning
│   ├── file_handlers.py            # File I/O operations
│   ├── formatters.py               # Data formatting utilities
│   ├── logger.py                   # Logging setup
│   └── validators.py               # Data validation
│
├── resources/                       # Static resources
│   ├── pharmacy.db                 # SQLite database (auto-created)
│   ├── config.ini                  # Application configuration
│   ├── backups/                    # Directory for backup files
│   ├── exports/                    # Directory for PDF/Excel exports
│   ├── logs/                       # Application logs directory
│   ├── images/
│   │   ├── logo.png
│   │   ├── icons/
│   │   └── splash.png
│   └── styles/
│       └── default.qss             # Qt stylesheets
│
├── tests/                           # Test suite
│   ├── __init__.py
│   ├── conftest.py                 # Pytest configuration
│   ├── test_database.py            # Database tests
│   ├── test_inventory.py           # Inventory logic tests
│   ├── test_sales.py               # Sales logic tests
│   ├── test_billing.py             # Billing logic tests
│   ├── test_customers.py           # Customer logic tests
│   └── test_validators.py          # Validator tests
│
└── docs/                            # Documentation
    ├── INSTALLATION.md
    ├── USER_MANUAL.md
    ├── DEVELOPER_GUIDE.md
    └── API_REFERENCE.md
```

## Development Workflow

### Setting Up Development Environment

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/pharmacy-ms.git
   cd pharmacy-ms
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   venv\Scripts\activate.bat  # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run development server**
   ```bash
   cd PharmacyMS
   python main.py
   ```

### Coding Standards

- **Python Style**: Follow PEP 8 guidelines
- **Naming Conventions**: Use descriptive names (snake_case for variables/functions, PascalCase for classes)
- **Type Hints**: Use type annotations for all function parameters and return values
- **Documentation**: Include docstrings for all classes and functions
- **Error Handling**: Use try-except blocks for database operations and file I/O
- **Logging**: Use the logging module instead of print statements
- **Security**: Hash passwords with bcrypt, encrypt sensitive data

### Testing Strategy

The project uses pytest for unit and integration testing:

- **Unit Tests**: Test individual functions and methods in isolation
- **Integration Tests**: Test interactions between components
- **Database Tests**: Use temporary SQLite databases for testing

To run tests:
```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_inventory.py

# Run tests with coverage
pytest --cov=PharmacyMS
```

## Architecture Overview

### MVC Pattern

The application follows the Model-View-Controller pattern:

- **Model**: Database models in `database/models.py`
- **View**: UI components in `ui/` directory
- **Controller**: Business logic in `business_logic/` directory

### Layered Architecture

1. **Presentation Layer** (`ui/`): Handles user interface and input/output
2. **Business Logic Layer** (`business_logic/`): Contains domain-specific logic and rules
3. **Data Access Layer** (`database/`): Manages database connections and operations
4. **Utility Layer** (`utils/`): Provides cross-cutting concerns like logging, encryption, backup

## Contribution Guidelines

### Branching Strategy

- `main`: Production-ready code
- `develop`: Integration branch for ongoing development
- `feature/*`: Feature branches for new functionality
- `bugfix/*`: Bug fix branches

### Pull Request Requirements

- All PRs must include appropriate tests
- Code must pass all existing tests
- Documentation updates for new features
- Follow coding standards and best practices
- Clear, descriptive commit messages

## Troubleshooting

### Common Development Issues

**Database Migration**: The application uses SQLite with automatic schema creation. For production deployments, consider using Alembic for database migrations.

**GUI Performance**: For large datasets, implement pagination and lazy loading in UI components.

**Dependency Conflicts**: Use virtual environments to isolate dependencies.

## Contact Information

For development questions or contributions, contact:
- Email: dev@pharmacyms.local
- GitHub: https://github.com/your-username/pharmacy-ms

© 2026 Pharmacy Management System. All rights reserved.