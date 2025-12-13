{
    'name': 'ZIS Intermediary Disbursement Demo Data',
    'version': '1.0',
    'category': 'Accounting',
    'summary': 'Demo data for ZIS Intermediary Disbursement module',
    'description': """
Demo data module for ZIS Intermediary Disbursement.
This module provides sample data to demonstrate the disbursement workflow through intermediary institutions:
- Sample intermediary institutions with different tiers
- Sample disbursement requests with various approval statuses
- Sample approval matrix configurations
- Sample approval levels
    """,
    'author': 'ZIS Team',
    'depends': [
        'base',
        'account',
        'zis_intermediary_disbursement',
        'zis_demo',  # Depends on the existing ZIS demo module for PSAK 409 compliance
    ],
    'data': [
        # Data will be loaded via post_init_hook
    ],
    'demo': [
        # All demo data is now loaded via Python code
    ],
    'installable': True,
    'auto_install': False,
    'application': False,
    'post_init_hook': 'post_init_hook',
}