#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os

# Tambahkan path ke Odoo
sys.path.insert(0, '/usr/lib/python3/dist-packages')

import odoo
from odoo import api, SUPERUSER_ID
from odoo.modules.registry import Registry

def main():
    # Konfigurasi database
    db_name = 'odoo'

    # Dapatkan registry
    registry = Registry.new(db_name)

    # Eksekusi dalam konteks transaksi
    with registry.cursor() as cr:
        env = api.Environment(cr, SUPERUSER_ID, {})

        # Cari data yang diperlukan
        donor_1 = env['res.partner'].search([('name', '=', 'Pak Budi Santoso')], limit=1)
        vendor_1 = env['res.partner'].search([('name', '=', 'CV. Pembangunan Umat')], limit=1)

        account_zakat_liab = env['account.account'].search([('code', '=', '210001')], limit=1)
        account_cash_amanah = env['account.account'].search([('code', '=', '110002')], limit=1)
        account_expense = env['account.account'].search([('code', '=', '500001')], limit=1)
        account_bank_amil = env['account.account'].search([('code', '=', '100002')], limit=1)

        journal_cash = env['account.journal'].search([('code', '=', 'AAC')], limit=1)
        journal_bank = env['account.journal'].search([('code', '=', 'OAB')], limit=1)

        print(f"Donor found: {donor_1}")
        print(f"Vendor found: {vendor_1}")
        print(f"Zakat liability account found: {account_zakat_liab}")
        print(f"Cash amanah account found: {account_cash_amanah}")
        print(f"Expense account found: {account_expense}")
        print(f"Bank amil account found: {account_bank_amil}")
        print(f"Cash journal found: {journal_cash}")
        print(f"Bank journal found: {journal_bank}")

        # Periksa apakah semua data ditemukan
        if not all([donor_1, vendor_1, account_zakat_liab, account_cash_amanah,
                   account_expense, account_bank_amil, journal_cash, journal_bank]):
            print("Beberapa data yang diperlukan tidak ditemukan.")
            return

        # Buat invoice Zakat
        zakat_invoice = env['account.move'].create({
            'name': '/',
            'move_type': 'entry',
            'partner_id': donor_1.id,
            'date': '2025-12-20',
            'currency_id': env.ref('base.IDR').id,
            'journal_id': journal_cash.id,
            'ref': 'Zakat Donation Receipt',
            'narration': 'Zakat received from donor as amanah (trust) to be distributed according to PSAK 409 standards. This is not organizational income.'
        })

        # Buat jurnal entry untuk invoice zakat
        env['account.move.line'].create([{
            'move_id': zakat_invoice.id,
            'name': 'Zakat Donation',
            'account_id': account_zakat_liab.id,
            'debit': 2000000,
            'credit': 0,
        }, {
            'move_id': zakat_invoice.id,
            'name': 'Cash Receipt for Zakat',
            'account_id': account_cash_amanah.id,
            'debit': 0,
            'credit': 2000000,
        }])

        print(f"Invoice Zakat created: ID {zakat_invoice.id}")

        # Buat vendor bill untuk transportasi
        transport_bill = env['account.move'].create({
            'name': '/',
            'move_type': 'entry',
            'partner_id': vendor_1.id,
            'date': '2025-12-25',
            'currency_id': env.ref('base.IDR').id,
            'journal_id': journal_bank.id,
            'ref': 'Zakat Distribution Transportation',
            'narration': 'Transportation cost for distributing zakat to recipients. This is an operational expense, not a reduction of amanah funds.'
        })

        # Buat jurnal entry untuk vendor bill transport
        env['account.move.line'].create([{
            'move_id': transport_bill.id,
            'name': 'Transportation Cost for Zakat Distribution',
            'account_id': account_expense.id,
            'debit': 500000,
            'credit': 0,
        }, {
            'move_id': transport_bill.id,
            'name': 'Bank Payment for Transportation',
            'account_id': account_bank_amil.id,
            'debit': 0,
            'credit': 500000,
        }])

        print(f"Vendor Bill Transport created: ID {transport_bill.id}")

        print("\nInvoices and vendor bills have been created successfully!")
        print("Note: You need to post these entries manually in the Odoo interface.")

if __name__ == "__main__":
    main()