#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script sederhana untuk membuat invoice dan vendor bills secara manual
"""

import xmlrpc.client

def create_zis_invoices_and_bills():
    """
    Fungsi untuk membuat invoice dan vendor bills secara manual melalui Odoo API
    """
    # Informasi koneksi ke Odoo
    url = 'http://localhost:8069'
    db = 'odoo'
    username = 'admin'
    password = 'admin'  # Ganti dengan password aktual Anda

    # Buat koneksi ke Odoo
    common = xmlrpc.client.ServerProxy('{}/xmlrpc/2/common'.format(url))
    
    try:
        # Dapatkan UID
        uid = common.authenticate(db, username, password, {})
        
        if not uid:
            print("Gagal autentikasi ke Odoo")
            return

        # Buat proxy untuk model
        models = xmlrpc.client.ServerProxy('{}/xmlrpc/2/object'.format(url))

        print("Berhasil terhubung ke Odoo")

        # Cari ID partner, akun, dan jurnal yang diperlukan
        # Cari donor
        donor_ids = models.execute_kw(db, uid, password, 'res.partner', 'search', 
                                     [[['name', 'ilike', 'Budi']], {'limit': 1}])
        vendor_ids = models.execute_kw(db, uid, password, 'res.partner', 'search', 
                                      [[['name', 'ilike', 'Pembangunan Umat']], {'limit': 1}])
        
        print(f"Donor IDs found: {donor_ids}")
        print(f"Vendor IDs found: {vendor_ids}")
        
        # Cari akun
        account_zakat_liab_ids = models.execute_kw(db, uid, password, 'account.account', 'search', 
                                                  [[['code', '=', '210001']], {'limit': 1}])
        account_cash_amanah_ids = models.execute_kw(db, uid, password, 'account.account', 'search', 
                                                   [[['code', '=', '110002']], {'limit': 1}])
        account_expense_ids = models.execute_kw(db, uid, password, 'account.account', 'search', 
                                               [[['code', '=', '500001']], {'limit': 1}])
        account_bank_amil_ids = models.execute_kw(db, uid, password, 'account.account', 'search', 
                                                 [[['code', '=', '100002']], {'limit': 1}])
        
        print(f"Account Zakat Liab IDs: {account_zakat_liab_ids}")
        print(f"Account Cash Amanah IDs: {account_cash_amanah_ids}")
        print(f"Account Expense IDs: {account_expense_ids}")
        print(f"Account Bank Amil IDs: {account_bank_amil_ids}")
        
        # Cari jurnal
        journal_cash_ids = models.execute_kw(db, uid, password, 'account.journal', 'search', 
                                            [[['code', '=', 'AAC']], {'limit': 1}])
        journal_bank_ids = models.execute_kw(db, uid, password, 'account.journal', 'search', 
                                            [[['code', '=', 'OAB']], {'limit': 1}])
        
        print(f"Journal Cash IDs: {journal_cash_ids}")
        print(f"Journal Bank IDs: {journal_bank_ids}")
        
        # Periksa apakah semua data yang diperlukan ditemukan
        if not all([donor_ids, vendor_ids, account_zakat_liab_ids, account_cash_amanah_ids, 
                   account_expense_ids, account_bank_amil_ids, journal_cash_ids, journal_bank_ids]):
            print("Beberapa data yang diperlukan tidak ditemukan. Pastikan modul ZIS Demo sudah diinstall dengan lengkap.")
            print("Harap periksa apakah semua akun, partner, dan jurnal telah dibuat.")
            return

        # Buat invoice Zakat
        zakat_invoice_id = models.execute_kw(db, uid, password, 'account.move', 'create', [{
            'name': '/',
            'move_type': 'entry',
            'partner_id': donor_ids[0] if donor_ids else False,
            'date': '2025-12-20',
            'currency_id': 13,  # IDR
            'journal_id': journal_cash_ids[0] if journal_cash_ids else False,
            'ref': 'Zakat Donation Receipt',
            'narration': 'Zakat received from donor as amanah (trust) to be distributed according to PSAK 409 standards. This is not organizational income.'
        }])
        
        # Buat jurnal entry untuk invoice zakat
        if zakat_invoice_id and account_zakat_liab_ids and account_cash_amanah_ids:
            models.execute_kw(db, uid, password, 'account.move.line', 'create', [{
                'move_id': zakat_invoice_id,
                'name': 'Zakat Donation',
                'account_id': account_zakat_liab_ids[0],
                'debit': 2000000,
                'credit': 0,
            }, {
                'move_id': zakat_invoice_id,
                'name': 'Cash Receipt for Zakat',
                'account_id': account_cash_amanah_ids[0],
                'debit': 0,
                'credit': 2000000,
            }])
        
            print(f"Invoice Zakat created: ID {zakat_invoice_id}")

        # Buat vendor bill untuk transportasi
        transport_bill_id = models.execute_kw(db, uid, password, 'account.move', 'create', [{
            'name': '/',
            'move_type': 'entry',
            'partner_id': vendor_ids[0] if vendor_ids else False,
            'date': '2025-12-25',
            'currency_id': 13,  # IDR
            'journal_id': journal_bank_ids[0] if journal_bank_ids else False,
            'ref': 'Zakat Distribution Transportation',
            'narration': 'Transportation cost for distributing zakat to recipients. This is an operational expense, not a reduction of amanah funds.'
        }])
        
        # Buat jurnal entry untuk vendor bill transport
        if transport_bill_id and account_expense_ids and account_bank_amil_ids:
            models.execute_kw(db, uid, password, 'account.move.line', 'create', [{
                'move_id': transport_bill_id,
                'name': 'Transportation Cost for Zakat Distribution',
                'account_id': account_expense_ids[0],
                'debit': 500000,
                'credit': 0,
            }, {
                'move_id': transport_bill_id,
                'name': 'Bank Payment for Transportation',
                'account_id': account_bank_amil_ids[0],
                'debit': 0,
                'credit': 500000,
            }])
        
            print(f"Vendor Bill Transport created: ID {transport_bill_id}")

        print("\nInvoices and vendor bills have been created successfully!")
        print("Note: You need to post these entries manually in the Odoo interface.")
        
    except Exception as e:
        print(f"Error occurred: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    create_zis_invoices_and_bills()