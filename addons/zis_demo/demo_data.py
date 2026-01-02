# -*- coding: utf-8 -*-
from odoo import api, SUPERUSER_ID
from datetime import datetime, timedelta

def post_init_hook(env):
    """Create sample data for ZIS accounting following PSAK 409 standards"""

    print("Starting post_init_hook for ZIS demo data...")

    # First, properly set up the chart of accounts for the company
    setup_chart_of_accounts(env)
    print("Chart of accounts setup completed.")

    # Then, create sample transactions following PSAK 409 standards
    create_sample_transactions(env)
    print("Sample transactions created.")

    # Then, create invoice receipts for donors
    create_invoice_receipts(env)
    print("Invoice receipts created.")

    # Finally, create vendor bills for distribution expenses
    create_vendor_bills(env)
    print("Vendor bills created.")

    print("PSAK 409 compliant ZIS demo data has been successfully created!")
    print("Key features implemented:")
    print("- Amanah (Trust) accounts for zakat, infak, and shodaqoh")
    print("- Liability accounts for distributable funds")
    print("- Income accounts for amil operational funds")
    print("- Invoice receipts for donors as proof of donation")
    print("- Vendor bills for distribution-related expenses")
    print("- Proper separation between amanah funds and operational funds")


def setup_chart_of_accounts(env):
    """Setup PSAK 409 compliant chart of accounts for the company"""
    company = env.ref('base.main_company')

    # Ensure required PSAK 409 accounts exist
    # Liability account for distributable zakat (PSAK 409 requirement)
    distribusi_zakat_account = env['account.account'].search([
        ('code', '=', '210001'),
        ('company_ids', 'in', company.id)
    ], limit=1)

    if not distribusi_zakat_account:
        distribusi_zakat_account = env['account.account'].create({
            'code': '210001',
            'name': 'Zakat yang Harus Didistribusikan',
            'account_type': 'liability_current',
            'reconcile': False,
            'company_ids': [(4, company.id)],
        })

    # Operational cash account (not amanah funds)
    cash_account = env['account.account'].search([
        ('code', '=', '100001'),
        ('company_ids', 'in', company.id)
    ], limit=1)

    if not cash_account:
        cash_account = env['account.account'].create({
            'code': '100001',
            'name': 'Kas Operasional Amil',
            'account_type': 'asset_cash',
            'reconcile': False,
            'company_ids': [(4, company.id)],
        })

    # Income account for amil
    income_amil_account = env['account.account'].search([
        ('code', '=', '400001'),
        ('company_ids', 'in', company.id)
    ], limit=1)

    if not income_amil_account:
        income_amil_account = env['account.account'].create({
            'code': '400001',
            'name': 'Pendapatan Amil Zakat',
            'account_type': 'income_other',
            'reconcile': False,
            'company_ids': [(4, company.id)],
        })

    # Update company with required PSAK 409 account links
    company_vals = {}

    # Only add fields that exist in this Odoo version and don't cause validation issues
    if hasattr(company, 'account_default_pos_reception_account_id') and not company.account_default_pos_reception_account_id:
        company_vals['account_default_pos_reception_account_id'] = cash_account.id
    if hasattr(company, 'account_journal_early_pay_discount_loss_account_id') and not company.account_journal_early_pay_discount_loss_account_id:
        company_vals['account_journal_early_pay_discount_loss_account_id'] = income_amil_account.id
    if hasattr(company, 'account_journal_early_pay_discount_gain_account_id') and not company.account_journal_early_pay_discount_gain_account_id:
        company_vals['account_journal_early_pay_discount_gain_account_id'] = income_amil_account.id

    # Only set these if they don't already have values to avoid overwriting
    if hasattr(company, 'account_default_receivable_account_id') and not company.account_default_receivable_account_id:
        company_vals['account_default_receivable_account_id'] = cash_account.id
    elif hasattr(company, 'account_receivable_id') and not company.account_receivable_id:
        company_vals['account_receivable_id'] = cash_account.id
    if hasattr(company, 'account_default_payable_account_id') and not company.account_default_payable_account_id:
        company_vals['account_default_payable_account_id'] = distribusi_zakat_account.id
    elif hasattr(company, 'account_payable_id') and not company.account_payable_id:
        company_vals['account_payable_id'] = distribusi_zakat_account.id

    # Skip tax account settings to avoid validation issues with missing tax records
    # if hasattr(company, 'account_sale_tax_id'):
    #     if not company.account_sale_tax_id:
    #         company_vals['account_sale_tax_id'] = income_amil_account.id
    # if hasattr(company, 'account_purchase_tax_id'):
    #     if not company.account_purchase_tax_id:
    #         company_vals['account_purchase_tax_id'] = distribusi_zakat_account.id

    if hasattr(company, 'account_bank_reconciliation_account') and not company.account_bank_reconciliation_account:
        company_vals['account_bank_reconciliation_account'] = cash_account.id

    if company_vals:
        company.write(company_vals)


def create_sample_transactions(env):
    """Create sample ZIS transactions following PSAK 409 standards"""

    # Get company
    company = env.ref('base.main_company', raise_if_not_found=False)
    if not company:
        company = env['res.company'].search([], limit=1)

    # Get the required accounts
    cash_amil = env['account.account'].search([('code', '=', '100001'), ('company_ids', 'in', company.id)], limit=1)  # Kas Operasional Amil
    cash_amanah = env['account.account'].search([('code', '=', '110002'), ('company_ids', 'in', company.id)], limit=1)  # Kas Amanah Zakat
    bank_amanah = env['account.account'].search([('code', '=', '110003'), ('company_ids', 'in', company.id)], limit=1)  # Rekening Amanah Zakat

    # Amanah accounts
    amanah_zakat = env['account.account'].search([('code', '=', '110001'), ('company_ids', 'in', company.id)], limit=1)  # Amanah Zakat
    amanah_infak = env['account.account'].search([('code', '=', '120001'), ('company_ids', 'in', company.id)], limit=1)  # Amanah Infak
    amanah_shodaqoh = env['account.account'].search([('code', '=', '130001'), ('company_ids', 'in', company.id)], limit=1)  # Amanah Shodaqoh

    # Distribusi (liability) accounts
    distribusi_zakat = env['account.account'].search([('code', '=', '210001'), ('company_ids', 'in', company.id)], limit=1)  # Zakat untuk Didistribusikan
    distribusi_infak = env['account.account'].search([('code', '=', '220001'), ('company_ids', 'in', company.id)], limit=1)  # Infak untuk Didistribusikan
    distribusi_shodaqoh = env['account.account'].search([('code', '=', '230001'), ('company_ids', 'in', company.id)], limit=1)  # Shodaqoh untuk Didistribusikan

    # Income accounts for amil
    income_amil_zakat = env['account.account'].search([('code', '=', '400001'), ('company_ids', 'in', company.id)], limit=1)  # Pendapatan Amil Zakat
    income_amil_infak = env['account.account'].search([('code', '=', '400002'), ('company_ids', 'in', company.id)], limit=1)  # Pendapatan Amil Infak
    income_amil_shodaqoh = env['account.account'].search([('code', '=', '400003'), ('company_ids', 'in', company.id)], limit=1)  # Pendapatan Amil Shodaqoh

    # Expense accounts for amil
    expense_distribusi_zakat = env['account.account'].search([('code', '=', '500001'), ('company_ids', 'in', company.id)], limit=1)  # Beban Distribusi Zakat
    expense_distribusi_infak = env['account.account'].search([('code', '=', '500002'), ('company_ids', 'in', company.id)], limit=1)  # Beban Distribusi Infak
    expense_distribusi_shodaqoh = env['account.account'].search([('code', '=', '500003'), ('company_ids', 'in', company.id)], limit=1)  # Beban Distribusi Shodaqoh

    # Get journals
    amanah_cash_journal = env['account.journal'].search([('code', '=', 'AAC'), ('company_id', '=', company.id)], limit=1)  # Kas Amanah Zakat
    amanah_bank_journal = env['account.journal'].search([('code', '=', 'AAB'), ('company_id', '=', company.id)], limit=1)  # Bank Amanah Zakat
    amil_sale_journal = env['account.journal'].search([('code', '=', 'PAM'), ('company_id', '=', company.id)], limit=1)  # Pendapatan Amil
    amanah_disbursements_journal = env['account.journal'].search([('code', '=', 'PSA'), ('company_id', '=', company.id)], limit=1)  # Penyaluran Amanah

    # Get partners
    donor_1 = env['res.partner'].search([('name', '=', 'Pak Budi Santoso')], limit=1)
    donor_2 = env['res.partner'].search([('name', '=', 'Ibu Siti Aminah')], limit=1)
    recipient_1 = env['res.partner'].search([('name', '=', 'Pak Ahmad Zaini')], limit=1)

    # Transaction 1: Zakat received in cash (PSAK 409 - Amanah funds)
    zakat_cash_date = datetime.now() - timedelta(days=30)
    zakat_cash_entry = env['account.move'].create({
        'date': zakat_cash_date.date(),
        'journal_id': amanah_cash_journal.id,
        'ref': 'Penerimaan Zakat Amanah - Pak Budi',
        'state': 'draft',
        'move_type': 'entry',
    })

    env['account.move.line'].create([{
        'move_id': zakat_cash_entry.id,
        'account_id': cash_amanah.id,
        'debit': 2000000,
        'credit': 0,
        'name': 'Penerimaan Kas Amanah Zakat',
    }, {
        'move_id': zakat_cash_entry.id,
        'account_id': distribusi_zakat.id,
        'debit': 0,
        'credit': 2000000,
        'name': 'Kewajiban Distribusi Zakat (PSAK 409)',
    }])

    zakat_cash_entry.action_post()

    # Transaction 2: Infak received via bank transfer (PSAK 409 - Amanah funds)
    infak_bank_date = datetime.now() - timedelta(days=25)
    infak_bank_entry = env['account.move'].create({
        'date': infak_bank_date.date(),
        'journal_id': amanah_bank_journal.id,
        'ref': 'Penerimaan Infak Amanah - Ibu Siti',
        'state': 'draft',
        'move_type': 'entry',
    })

    env['account.move.line'].create([{
        'move_id': infak_bank_entry.id,
        'account_id': bank_amanah.id,
        'debit': 5000000,
        'credit': 0,
        'name': 'Penerimaan Bank Amanah Infak',
    }, {
        'move_id': infak_bank_entry.id,
        'account_id': distribusi_infak.id,
        'debit': 0,
        'credit': 5000000,
        'name': 'Kewajiban Distribusi Infak (PSAK 409)',
    }])

    infak_bank_entry.action_post()

    # Transaction 3: Zakat disbursement (PSAK 409 - Distribution reduces liability)
    zakat_disburse_date = datetime.now() - timedelta(days=20)
    zakat_disburse_entry = env['account.move'].create({
        'date': zakat_disburse_date.date(),
        'journal_id': amanah_disbursements_journal.id,
        'ref': 'Penyaluran Zakat kepada Mustahik',
        'state': 'draft',
        'move_type': 'entry',
    })

    env['account.move.line'].create([{
        'move_id': zakat_disburse_entry.id,
        'account_id': distribusi_zakat.id,
        'debit': 1000000,  # Reduce liability when distributing zakat
        'credit': 0,
        'name': 'Kurangi Kewajiban Distribusi Zakat',
    }, {
        'move_id': zakat_disburse_entry.id,
        'account_id': cash_amanah.id,
        'debit': 0,
        'credit': 1000000,
        'name': 'Pengeluaran Kas Amanah Zakat',
    }])

    zakat_disburse_entry.action_post()

    # Transaction 4: Record amil operational income
    amil_income_date = datetime.now() - timedelta(days=15)
    amil_income_entry = env['account.move'].create({
        'date': amil_income_date.date(),
        'journal_id': amil_sale_journal.id,
        'ref': 'Terimaan Fee Operasional Amil',
        'state': 'draft',
        'move_type': 'entry',
    })

    env['account.move.line'].create([{
        'move_id': amil_income_entry.id,
        'account_id': income_amil_zakat.id,
        'credit': 100000,
        'debit': 0,
        'name': 'Pendapatan Fee Operasional Amil',
    }, {
        'move_id': amil_income_entry.id,
        'account_id': cash_amil.id,  # Operational cash account
        'credit': 0,
        'debit': 100000,
        'name': 'Penerimaan Kas Operasional dari Fee Amil',
    }])

    amil_income_entry.action_post()

    print("PSAK 409 compliant sample transactions have been created successfully!")
    print("Transactions created following PSAK 409:")
    print("- 4 Journal entries with proper amanah/liability tracking")
    print("- Complete separation of amanah funds and operational funds")
    print("- Proper liability tracking for distributable funds")


def create_invoice_receipts(env):
    """Create receipt entries for donors as proof of donation following PSAK 409 standards"""

    # Get company
    company = env.ref('base.main_company', raise_if_not_found=False)
    if not company:
        company = env['res.company'].search([], limit=1)

    # Get the required accounts
    distribusi_zakat = env['account.account'].search([('code', '=', '210001'), ('company_ids', 'in', company.id)], limit=1)  # Zakat untuk Didistribusikan
    distribusi_infak = env['account.account'].search([('code', '=', '220001'), ('company_ids', 'in', company.id)], limit=1)  # Infak untuk Didistribusikan
    distribusi_shodaqoh = env['account.account'].search([('code', '=', '230001'), ('company_ids', 'in', company.id)], limit=1)  # Shodaqoh untuk Didistribusikan
    cash_amanah = env['account.account'].search([('code', '=', '110002'), ('company_ids', 'in', company.id)], limit=1)  # Kas Amanah Zakat
    bank_amanah = env['account.account'].search([('code', '=', '110003'), ('company_ids', 'in', company.id)], limit=1)  # Rekening Amanah Zakat

    # Get journals
    amanah_receipts_journal = env['account.journal'].search([('code', '=', 'RPA'), ('company_id', '=', company.id)], limit=1)  # Penerimaan Amanah

    # Get partners
    donor_1 = env['res.partner'].search([('name', '=', 'Pak Budi Santoso')], limit=1)
    donor_2 = env['res.partner'].search([('name', '=', 'Ibu Siti Aminah')], limit=1)
    donor_3 = env['res.partner'].search([('name', '=', 'PT. Maju Jaya Abadi')], limit=1)

    # Create receipt entry for Zakat donation
    zakat_receipt = env['account.move'].create({
        'name': 'RCT/ZIS/ZAKAT/001',
        'move_type': 'entry',
        'partner_id': donor_1.id,
        'date': datetime.now().date(),
        'currency_id': env.ref('base.IDR').id,
        'journal_id': amanah_receipts_journal.id,
        'ref': 'Zakat Donation Receipt',
        'narration': 'Zakat received from donor as amanah (trust) to be distributed according to PSAK 409 standards. This is not organizational income.',
    })

    env['account.move.line'].create([{
        'move_id': zakat_receipt.id,
        'name': 'Zakat Donation',
        'account_id': distribusi_zakat.id,
        'debit': 2000000,
        'credit': 0,
        'quantity': 1,
        'price_unit': 2000000,
    }, {
        'move_id': zakat_receipt.id,
        'name': 'Cash Receipt for Zakat',
        'account_id': cash_amanah.id,
        'debit': 0,
        'credit': 2000000,
        'quantity': 1,
        'price_unit': 2000000,
    }])

    # Create receipt entry for Infak donation
    infak_receipt = env['account.move'].create({
        'name': 'RCT/ZIS/INFAK/001',
        'move_type': 'entry',
        'partner_id': donor_2.id,
        'date': datetime.now().date(),
        'currency_id': env.ref('base.IDR').id,
        'journal_id': amanah_receipts_journal.id,
        'ref': 'Infak Donation Receipt',
        'narration': 'Infak received from donor as amanah (trust) to be distributed according to PSAK 409 standards. This is not organizational income.',
    })

    env['account.move.line'].create([{
        'move_id': infak_receipt.id,
        'name': 'Infak Donation',
        'account_id': distribusi_infak.id,
        'debit': 5000000,
        'credit': 0,
        'quantity': 1,
        'price_unit': 5000000,
    }, {
        'move_id': infak_receipt.id,
        'name': 'Bank Receipt for Infak',
        'account_id': bank_amanah.id,
        'debit': 0,
        'credit': 5000000,
        'quantity': 1,
        'price_unit': 5000000,
    }])

    # Create receipt entry for Shodaqoh donation
    shodaqoh_receipt = env['account.move'].create({
        'name': 'RCT/ZIS/SHODAQOH/001',
        'move_type': 'entry',
        'partner_id': donor_3.id,
        'date': datetime.now().date(),
        'currency_id': env.ref('base.IDR').id,
        'journal_id': amanah_receipts_journal.id,
        'ref': 'Shodaqoh Donation Receipt',
        'narration': 'Shodaqoh received from donor as amanah (trust) to be distributed according to PSAK 409 standards. This is not organizational income.',
    })

    env['account.move.line'].create([{
        'move_id': shodaqoh_receipt.id,
        'name': 'Shodaqoh Donation',
        'account_id': distribusi_shodaqoh.id,
        'debit': 1500000,
        'credit': 0,
        'quantity': 1,
        'price_unit': 1500000,
    }, {
        'move_id': shodaqoh_receipt.id,
        'name': 'Cash Receipt for Shodaqoh',
        'account_id': cash_amanah.id,
        'debit': 0,
        'credit': 1500000,
        'quantity': 1,
        'price_unit': 1500000,
    }])

    # Post all receipt entries
    zakat_receipt.action_post()
    infak_receipt.action_post()
    shodaqoh_receipt.action_post()

    print("Receipt entries for donors have been created successfully!")
    print("Receipt entries created following PSAK 409:")
    print("- 3 Receipt entries for zakat, infak, and shodaqoh donations")
    print("- Properly linked to liability and asset accounts as per PSAK 409")
    print("- Clear indication that these are amanah, not organizational income")


def create_vendor_bills(env):
    """Create journal entries for distribution-related expenses following PSAK 409 standards"""

    # Get company
    company = env.ref('base.main_company', raise_if_not_found=False)
    if not company:
        company = env['res.company'].search([], limit=1)

    # Get the required accounts
    expense_distribusi_zakat = env['account.account'].search([('code', '=', '500001'), ('company_ids', 'in', company.id)], limit=1)  # Beban Distribusi Zakat
    bank_amil = env['account.account'].search([('code', '=', '100002'), ('company_ids', 'in', company.id)], limit=1)  # Rekening Operasional Amil

    # Get journals
    ops_bank_journal = env['account.journal'].search([('code', '=', 'OAB'), ('company_id', '=', company.id)], limit=1)  # Bank Operasional Amil

    # Get partners
    vendor_1 = env['res.partner'].search([('name', '=', 'CV. Pembangunan Umat')], limit=1)

    # Create journal entry for transportation cost
    transport_entry = env['account.move'].create({
        'name': 'BILL/ZIS/TRANS/001',
        'move_type': 'entry',
        'partner_id': vendor_1.id,
        'date': datetime.now().date(),
        'currency_id': env.ref('base.IDR').id,
        'journal_id': ops_bank_journal.id,
        'ref': 'Zakat Distribution Transportation',
        'narration': 'Transportation cost for distributing zakat to recipients. This is an operational expense, not a reduction of amanah funds.',
    })

    env['account.move.line'].create([{
        'move_id': transport_entry.id,
        'name': 'Transportation Cost for Zakat Distribution',
        'account_id': expense_distribusi_zakat.id,
        'debit': 500000,
        'credit': 0,
        'quantity': 1,
        'price_unit': 500000,
    }, {
        'move_id': transport_entry.id,
        'name': 'Bank Payment for Transportation',
        'account_id': bank_amil.id,
        'debit': 0,
        'credit': 500000,
        'quantity': 1,
        'price_unit': 500000,
    }])

    # Create journal entry for administrative cost
    admin_entry = env['account.move'].create({
        'name': 'BILL/ZIS/ADMIN/001',
        'move_type': 'entry',
        'partner_id': vendor_1.id,
        'date': datetime.now().date(),
        'currency_id': env.ref('base.IDR').id,
        'journal_id': ops_bank_journal.id,
        'ref': 'Zakat Distribution Administration',
        'narration': 'Administrative cost for distributing zakat to recipients. This is an operational expense, not a reduction of amanah funds.',
    })

    env['account.move.line'].create([{
        'move_id': admin_entry.id,
        'name': 'Administrative Cost for Zakat Distribution',
        'account_id': expense_distribusi_zakat.id,
        'debit': 300000,
        'credit': 0,
        'quantity': 1,
        'price_unit': 300000,
    }, {
        'move_id': admin_entry.id,
        'name': 'Bank Payment for Administration',
        'account_id': bank_amil.id,
        'debit': 0,
        'credit': 300000,
        'quantity': 1,
        'price_unit': 300000,
    }])

    # Post all journal entries
    transport_entry.action_post()
    admin_entry.action_post()

    print("Journal entries for distribution expenses have been created successfully!")
    print("Journal entries created following PSAK 409:")
    print("- 2 Journal entries for transportation and administrative costs")
    print("- Properly linked to operational expense and bank accounts")
    print("- Clear indication that these are operational expenses, not amanah fund reductions")