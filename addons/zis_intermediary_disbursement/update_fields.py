# -*- coding: utf-8 -*-
from odoo import api, SUPERUSER_ID

def update_disbursement_request_fields(cr, registry):
    """Update existing records with new fields to ensure they exist in database"""
    env = api.Environment(cr, SUPERUSER_ID, {})

    # Add the new columns to the table if they don't exist
    # This is to ensure that the database has the columns before views are loaded

    # Check if the columns exist and create them if they don't
    cr.execute("""
        SELECT column_name
        FROM information_schema.columns
        WHERE table_name = 'zis_disbursement_request'
        AND column_name IN (
            'require_physical_approval_1',
            'require_physical_approval_2',
            'require_physical_approval_3',
            'require_physical_approval_4',
            'physical_approval_1_document',
            'physical_approval_1_document_name',
            'physical_approval_1_date',
            'physical_approval_1_status',
            'physical_approval_2_document',
            'physical_approval_2_document_name',
            'physical_approval_2_date',
            'physical_approval_2_status',
            'physical_approval_3_document',
            'physical_approval_3_document_name',
            'physical_approval_3_date',
            'physical_approval_3_status',
            'physical_approval_4_document',
            'physical_approval_4_document_name',
            'physical_approval_4_date',
            'physical_approval_4_status'
        )
    """)

    existing_columns = [row[0] for row in cr.fetchall()]

    # Add missing boolean columns
    missing_boolean_columns = [
        'require_physical_approval_1', 'require_physical_approval_2',
        'require_physical_approval_3', 'require_physical_approval_4'
    ]

    for col in missing_boolean_columns:
        if col not in existing_columns:
            cr.execute(f"ALTER TABLE zis_disbursement_request ADD COLUMN {col} BOOLEAN")

    # Update partner_id in existing disbursement requests to match intermediary_id
    disbursement_requests = env['zis.disbursement.request'].search([])
    for request in disbursement_requests:
        if request.intermediary_id:
            request.write({'partner_id': request.intermediary_id.id})


def migrate_intermediary_to_partner(cr, registry):
    """Migrate existing intermediary institutions to be proper partners"""
    env = api.Environment(cr, SUPERUSER_ID, {})

    # Update existing intermediary institutions to have is_intermediary=True and supplier_rank=1
    intermediary_institutions = env['zis.intermediary.institution'].search([])
    for intermediary in intermediary_institutions:
        intermediary.write({
            'is_intermediary': True,
            'supplier_rank': 1  # Mark as supplier for accounting purposes
        })

    # Add missing status columns
    missing_status_columns = [
        'physical_approval_1_status', 'physical_approval_2_status',
        'physical_approval_3_status', 'physical_approval_4_status'
    ]
    
    for col in missing_status_columns:
        if col not in existing_columns:
            cr.execute(f"ALTER TABLE zis_disbursement_request ADD COLUMN {col} varchar DEFAULT 'not_required'")
    
    # Add missing date columns
    missing_date_columns = [
        'physical_approval_1_date', 'physical_approval_2_date',
        'physical_approval_3_date', 'physical_approval_4_date'
    ]
    
    for col in missing_date_columns:
        if col not in existing_columns:
            cr.execute(f"ALTER TABLE zis_disbursement_request ADD COLUMN {col} date")
    
    # Add missing text columns
    missing_text_columns = [
        'physical_approval_1_document_name', 'physical_approval_2_document_name',
        'physical_approval_3_document_name', 'physical_approval_4_document_name'
    ]
    
    for col in missing_text_columns:
        if col not in existing_columns:
            cr.execute(f"ALTER TABLE zis_disbursement_request ADD COLUMN {col} varchar")
    
    # Initialize existing records with default values
    env.cr.execute("""
        UPDATE zis_disbursement_request 
        SET 
            require_physical_approval_1 = COALESCE(require_physical_approval_1, false),
            require_physical_approval_2 = COALESCE(require_physical_approval_2, false),
            require_physical_approval_3 = COALESCE(require_physical_approval_3, false),
            require_physical_approval_4 = COALESCE(require_physical_approval_4, false),
            physical_approval_1_status = COALESCE(physical_approval_1_status, 'not_required'),
            physical_approval_2_status = COALESCE(physical_approval_2_status, 'not_required'),
            physical_approval_3_status = COALESCE(physical_approval_3_status, 'not_required'),
            physical_approval_4_status = COALESCE(physical_approval_4_status, 'not_required')
    """)