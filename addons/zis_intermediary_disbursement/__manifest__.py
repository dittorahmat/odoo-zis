{
    'name': 'ZIS Intermediary Disbursement',
    'version': '1.0',
    'category': 'Accounting',
    'summary': 'Manage ZIS disbursement through intermediary institutions with approval workflow',
    'description': """
ZIS Intermediary Disbursement Management
=========================================

This module provides functionality for managing ZIS (Zakat, Infak, Shodaqoh) disbursement through intermediary institutions with a comprehensive approval workflow as required by PSAK 409 standards.

Key Features:
- Intermediary institution management with tier classification (Tier 1, Tier 2, Tier 3)
- Multi-level approval workflow based on transaction amount and intermediary tier
- Integration with existing ZIS accounting structure (PSAK 409 compliant)
- Document management for MOUs and other agreements
- Performance tracking for intermediary institutions
- Comprehensive audit trail and reporting

Approval Matrix:
- Amount < Rp 50,000,000: Max 2 approvals
- Amount Rp 50,000,000 - Rp 200,000,000: Min 3 approvals
- Amount > Rp 200,000,000: Max 4 approvals
- Tier 1: Min 2 approvals
- Tier 2: Min 3 approvals
- Tier 3: Required 4 approvals
    """,
    'author': 'ZIS Team',
    'depends': [
        'base',
        'account',
        'zis_demo',  # Depends on the existing ZIS demo module for PSAK 409 compliance
    ],
    'data': [
        'security/ir.model.access.csv',
        'security/zis_intermediary_security.xml',
        'views/zis_intermediary_views.xml',
        'views/zis_disbursement_request_views.xml',
        'views/zis_menuitems.xml',
        'views/zis_approval_matrix_views.xml',
        'data/ir_sequence_data.xml',
        'data/zis_approval_level_data.xml',
        'data/zis_approval_matrix_data.xml',
    ],
    'demo': [
        'data/zis_intermediary_demo.xml',
        'data/zis_disbursement_request_demo.xml',
    ],
    'installable': True,
    'auto_install': False,
    'application': False,
}