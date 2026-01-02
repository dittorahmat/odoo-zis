#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script untuk membuat invoice dan vendor bills secara manual untuk modul ZIS Demo
"""

import os
import sys
import odoo

def create_zis_invoices_and_bills():
    """
    Fungsi untuk membuat invoice dan vendor bills secara manual
    """
    # Inisialisasi Odoo
    odoo.tools.config.parse_config(['--config=/etc/odoo/odoo.conf'])

    # Mulai registry
    registry = odoo.registry(odoo.tools.config['db_name'])
    
    with registry.cursor() as cr:
        uid = odoo.SUPERUSER_ID
        env = odoo.api.Environment(cr, uid, {})

        # Dapatkan referensi ke model-model yang dibutuhkan
        move_model = env['account.move']
        partner_model = env['res.partner']
        account_model = env['account.account']
        journal_model = env['account.journal']

        # Dapatkan data yang dibutuhkan
        donor_1 = partner_model.search([('name', '=', 'Pak Budi Santoso')], limit=1)
        donor_2 = partner_model.search([('name', '=', 'Ibu Siti Aminah')], limit=1)
        donor_3 = partner_model.search([('name', '=', 'PT. Maju Jaya Abadi')], limit=1)
        
        vendor_1 = partner_model.search([('name', '=', 'CV. Pembangunan Umat')], limit=1)

        # Dapatkan akun-akun yang dibutuhkan
        distribusi_zakat = account_model.search([('code', '=', '210001')], limit=1)  # Zakat yang Harus Didistribusikan
        distribusi_infak = account_model.search([('code', '=', '220001')], limit=1)  # Infak yang Harus Didistribusikan
        distribusi_shodaqoh = account_model.search([('code', '=', '230001')], limit=1)  # Shodaqoh yang Harus Didistribusikan
        
        cash_amanah = account_model.search([('code', '=', '110002')], limit=1)  # Kas Amanah Zakat
        bank_amanah = account_model.search([('code', '=', '110003')], limit=1)  # Rekening Amanah Zakat
        
        expense_distribusi_zakat = account_model.search([('code', '=', '500001')], limit=1)  # Beban Distribusi Zakat
        bank_amil = account_model.search([('code', '=', '100002')], limit=1)  # Rekening Operasional Amil

        # Dapatkan jurnal-jurnal yang dibutuhkan
        journal_amanah_cash = journal_model.search([('code', '=', 'AAC')], limit=1)  # Kas Amanah Zakat
        journal_amanah_bank = journal_model.search([('code', '=', 'AAB')], limit=1)  # Bank Amanah Zakat
        journal_ops_bank = journal_model.search([('code', '=', 'OAB')], limit=1)  # Bank Operasional Amil

        # 1. Buat invoice untuk Zakat Donation
        if donor_1 and distribusi_zakat and cash_amanah and journal_amanah_cash:
            zakat_invoice = move_model.create({
                'name': 'RCT/ZIS/ZAKAT/001',
                'move_type': 'entry',
                'partner_id': donor_1.id,
                'date': odoo.fields.Date.today(),
                'currency_id': env.ref('base.IDR').id,
                'journal_id': journal_amanah_cash.id,
                'ref': 'Zakat Donation Receipt',
                'narration': 'Zakat received from donor as amanah (trust) to be distributed according to PSAK 409 standards. This is not organizational income.',
            })

            move_model.line_ids.create({
                'move_id': zakat_invoice.id,
                'name': 'Zakat Donation',
                'account_id': distribusi_zakat.id,
                'debit': 2000000,
                'credit': 0,
            })

            move_model.line_ids.create({
                'move_id': zakat_invoice.id,
                'name': 'Cash Receipt for Zakat',
                'account_id': cash_amanah.id,
                'debit': 0,
                'credit': 2000000,
            })

            print(f"Invoice Zakat created: {zakat_invoice.name}")

        # 2. Buat invoice untuk Infak Donation
        if donor_2 and distribusi_infak and bank_amanah and journal_amanah_bank:
            infak_invoice = move_model.create({
                'name': 'RCT/ZIS/INFAK/001',
                'move_type': 'entry',
                'partner_id': donor_2.id,
                'date': odoo.fields.Date.today(),
                'currency_id': env.ref('base.IDR').id,
                'journal_id': journal_amanah_bank.id,
                'ref': 'Infak Donation Receipt',
                'narration': 'Infak received from donor as amanah (trust) to be distributed according to PSAK 409 standards. This is not organizational income.',
            })

            move_model.line_ids.create({
                'move_id': infak_invoice.id,
                'name': 'Infak Donation',
                'account_id': distribusi_infak.id,
                'debit': 5000000,
                'credit': 0,
            })

            move_model.line_ids.create({
                'move_id': infak_invoice.id,
                'name': 'Bank Receipt for Infak',
                'account_id': bank_amanah.id,
                'debit': 0,
                'credit': 5000000,
            })

            print(f"Invoice Infak created: {infak_invoice.name}")

        # 3. Buat invoice untuk Shodaqoh Donation
        if donor_3 and distribusi_shodaqoh and cash_amanah and journal_amanah_cash:
            shodaqoh_invoice = move_model.create({
                'name': 'RCT/ZIS/SHODAQOH/001',
                'move_type': 'entry',
                'partner_id': donor_3.id,
                'date': odoo.fields.Date.today(),
                'currency_id': env.ref('base.IDR').id,
                'journal_id': journal_amanah_cash.id,
                'ref': 'Shodaqoh Donation Receipt',
                'narration': 'Shodaqoh received from donor as amanah (trust) to be distributed according to PSAK 409 standards. This is not organizational income.',
            })

            move_model.line_ids.create({
                'move_id': shodaqoh_invoice.id,
                'name': 'Shodaqoh Donation',
                'account_id': distribusi_shodaqoh.id,
                'debit': 1500000,
                'credit': 0,
            })

            move_model.line_ids.create({
                'move_id': shodaqoh_invoice.id,
                'name': 'Cash Receipt for Shodaqoh',
                'account_id': cash_amanah.id,
                'debit': 0,
                'credit': 1500000,
            })

            print(f"Invoice Shodaqoh created: {shodaqoh_invoice.name}")

        # 4. Buat vendor bill untuk Transportation Cost
        if vendor_1 and expense_distribusi_zakat and bank_amil and journal_ops_bank:
            transport_bill = move_model.create({
                'name': 'ENT/ZIS/TRANS/001',
                'move_type': 'entry',
                'partner_id': vendor_1.id,
                'date': odoo.fields.Date.today(),
                'currency_id': env.ref('base.IDR').id,
                'journal_id': journal_ops_bank.id,
                'ref': 'Zakat Distribution Transportation',
                'narration': 'Transportation cost for distributing zakat to recipients. This is an operational expense, not a reduction of amanah funds.',
            })

            move_model.line_ids.create({
                'move_id': transport_bill.id,
                'name': 'Transportation Cost for Zakat Distribution',
                'account_id': expense_distribusi_zakat.id,
                'debit': 500000,
                'credit': 0,
            })

            move_model.line_ids.create({
                'move_id': transport_bill.id,
                'name': 'Bank Payment for Transportation',
                'account_id': bank_amil.id,
                'debit': 0,
                'credit': 500000,
            })

            print(f"Vendor Bill Transport created: {transport_bill.name}")

        # 5. Buat vendor bill untuk Administrative Cost
        if vendor_1 and expense_distribusi_zakat and bank_amil and journal_ops_bank:
            admin_bill = move_model.create({
                'name': 'ENT/ZIS/ADMIN/001',
                'move_type': 'entry',
                'partner_id': vendor_1.id,
                'date': odoo.fields.Date.today(),
                'currency_id': env.ref('base.IDR').id,
                'journal_id': journal_ops_bank.id,
                'ref': 'Zakat Distribution Administration',
                'narration': 'Administrative cost for distributing zakat to recipients. This is an operational expense, not a reduction of amanah funds.',
            })

            move_model.line_ids.create({
                'move_id': admin_bill.id,
                'name': 'Administrative Cost for Zakat Distribution',
                'account_id': expense_distribusi_zakat.id,
                'debit': 300000,
                'credit': 0,
            })

            move_model.line_ids.create({
                'move_id': admin_bill.id,
                'name': 'Bank Payment for Administration',
                'account_id': bank_amil.id,
                'debit': 0,
                'credit': 300000,
            })

            print(f"Vendor Bill Admin created: {admin_bill.name}")

        print("All invoices and vendor bills have been created successfully!")

if __name__ == "__main__":
    create_zis_invoices_and_bills()