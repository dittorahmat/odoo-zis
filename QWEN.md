# Odoo ZIS (Zakat, Infak, Shodaqoh) Management System

## Project Overview

This is an Odoo-based system for managing ZIS (Zakat, Infak, Shodaqoh) operations, designed to comply with PSAK 409 standards for Islamic charitable organizations. The system includes modules for accounting, budget management, and disbursement through intermediary institutions with comprehensive approval workflows.

The main goal is to provide a complete solution for ZIS organizations to manage their financial operations, from donation collection to disbursement, while maintaining compliance with Islamic accounting standards that treat ZIS funds as amanah (trust/liability) rather than organizational assets.

## Key Components

### Core Modules
- **base_accounting_kit**: A comprehensive accounting module for Odoo 19 that provides advanced accounting features
- **base_account_budget**: Budget management module for planning and tracking ZIS funds
- **zis_demo**: Sample data and configurations for ZIS operations including accounts, journals, and partners
- **zis_intermediary_disbursement**: Module for managing ZIS disbursement through intermediary institutions with approval workflows
- **zis_crowdfunding**: Module (not fully explored) for crowdfunding operations
- **zis_intermediary_disbursement**: Custom module for managing disbursement to intermediary institutions

### Key Features
- PSAK 409 compliance for Islamic accounting
- Multi-tier approval system for disbursements
- Budget planning and management
- Comprehensive reporting capabilities
- Customizable approval matrix based on amount and intermediary tier
- Hybrid approval system supporting both digital and physical approvals

## Project Structure

```
D:\development\odoo\
├── docker-compose.yml          # Docker configuration for Odoo and PostgreSQL
├── Dockerfile                  # Docker build configuration
├── install_zis_demo.py         # Installation script for ZIS demo data
├── smtp.md                     # SMTP configuration documentation
├── zis_accounting_guide.md     # Complete guide for ZIS accounting operations
├── zis_operational_guide.md    # Operational procedures guide
├── ZIS.md                      # Main ZIS system documentation
├── addons\                     # Odoo add-on modules
│   ├── base_accounting_kit-19.0.1.0.0 (1).zip
│   ├── zis_demo.zip
│   ├── base_account_budget\    # Budget management module
│   ├── base_accounting_kit\    # Main accounting module
│   ├── zis_crowdfunding\       # Crowdfunding module
│   ├── zis_demo\              # Demo data module
│   └── zis_intermediary_disbursement\  # Disbursement module
└── backup\                     # Database backup directory
    └── zis_database_backup.sql
```

## Building and Running

The system uses Docker for deployment:

1. **Starting the System:**
   ```bash
   docker-compose up -d
   ```

2. **Accessing Odoo:**
   - Navigate to http://localhost:8069
   - Default credentials typically used during setup

3. **Installing Modules:**
   - Access Odoo web interface
   - Go to Apps menu
   - Search for and install required modules
   - The system has been configured with proper ZIS accounting structure

4. **Configuration:**
   - The system has been configured for Indonesian Rupiah (IDR) as default currency
   - Chart of accounts set up according to PSAK 409 requirements
   - Intermediary institutions and approval workflows configured

## Key Functionality

### ZIS Disbursement Management
The system features a sophisticated multi-level approval workflow:
- **Tier Classification**: Intermediary institutions classified as Tier 1 (Established with Excellent Track Record), Tier 2 (Established with Good Track Record), and Tier 3 (New or Unproven Institution)
- **Amount-Based Approvals**: Different approval requirements based on transaction amounts
- **Customizable Approval Matrix**: Configurable rules for approval counts based on amount ranges and intermediary tiers

### Hybrid Approval System
- **Digital and Physical Approvals**: The system supports both digital approvals in Odoo and physical approvals with document uploads
- **Parallel Processing**: Digital and physical approvals can run in parallel
- **Conditional Requirements**: Physical approval requirements configurable via matrix configuration
- **Document Upload**: Functionality to upload physical approval documents as proof
- **Status Tracking**: Comprehensive tracking of both digital and physical approval statuses

### Financial Reporting
- Compliance with PSAK 409 accounting principles
- Separate accounting for amanah (trust) and operational funds
- Comprehensive audit trail for all transactions

## Development Conventions

### Code Structure
- The system follows Odoo's standard module structure
- Models are defined in the `models/` directory of each module
- Views are defined in the `views/` directory
- Security configurations are in `security/`
- Data files are in `data/`

### PSAK 409 Compliance
- ZIS funds are treated as liabilities, not organizational assets
- Proper segregation between ZIS funds and operational funds
- Trust-based accounting approach required by Indonesian accounting standards

### Approval Workflow Logic
- Approval requirements determined by amount and intermediary tier
- Matrix-based configuration allows flexible rule definitions
- Both digital and physical approval tracks supported
- Workflow logic considers both approval types before advancing

## Known Issues and Limitations

### Search View Group By Issue
- The group by functionality in the approval matrix search view causes parsing errors
- Individual fields for physical approval requirements (require_physical_approval_X) work correctly
- As a workaround, the search view includes the physical approval fields without the group by feature
- This limitation does not affect the core functionality of the hybrid approval system

## Documentation

Several key documents are available:
- `zis_accounting_guide.md`: Comprehensive guide for ZIS accounting operations
- `zis_operational_guide.md`: Operational procedures and best practices
- `ZIS.md`: Main ZIS system overview
- `smtp.md`: SMTP configuration for email notifications
- `USER-GUIDE.md`: User guide for the intermediary disbursement module

## Files Explored

The following files were examined during analysis:
- `docker-compose.yml` - Docker configuration
- `zis_accounting_guide.md` - Comprehensive ZIS accounting guide
- `ZIS.md` - Main ZIS system documentation
- `addons\zis_intermediary_disbursement\README.md` - Disbursement module documentation
- `addons\zis_intermediary_disbursement\models\zis_disbursement_request.py` - Core disbursement model
- `addons\zis_demo\__manifest__.py` - ZIS demo module manifest
- `addons\base_accounting_kit\__manifest__.py` - Main accounting kit manifest
- `install_zis_demo.py` - Installation script for demo data

This system provides a comprehensive platform for managing ZIS operations with full compliance to Islamic accounting standards and sophisticated approval workflows.