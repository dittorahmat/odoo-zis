{
    'name': 'ZIS Demo Data',
    'version': '3.5',
    'category': 'Accounting',
    'summary': 'Demo data for ZIS (Zakat, Infak, Shodaqoh) accounting',
    'description': """
Demo data module for ZIS accounting based on Base Accounting Kit.
This module provides sample data to demonstrate the flow of ZIS operations:
- Donations received (Zakat, Infak, Shodaqoh)
- Fund management
- Disbursement to recipients
- Reporting
    """,
    'author': 'ZIS Team',
    'depends': [
        'base',
        'account',
        'base_accounting_kit',
    ],
    'data': [
        'data/account_groups_demo.xml',
        'data/accounts_demo.xml',
        'data/journals_demo.xml',
        'data/partners_demo.xml',
        'data/invoices_demo_simple.xml',
        'data/res_company_currency_data.xml',
    ],
    'demo': [
        'demo/account_groups_demo.xml',
        'demo/accounts_demo.xml',
        'demo/journals_demo.xml',
        'demo/partners_demo.xml',
    ],
    'installable': True,
    'auto_install': False,
    'application': False,
    'post_init_hook': 'post_init_hook',
}