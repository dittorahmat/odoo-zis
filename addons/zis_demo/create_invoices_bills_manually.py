#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script untuk membuat invoice dan vendor bills secara manual untuk modul ZIS Demo
"""

import xmlrpc.client

def create_zis_invoices_and_bills_manually():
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

        # Ambil data yang diperlukan dari database
        # Cari partner donatur
        donor_1_ids = models.execute_kw(db, uid, password,
            'res.partner', 'search', 
            [[['name', '=', 'Pak Budi Santoso']]],
            {'limit': 1})
            
        donor_2_ids = models.execute_kw(db, uid, password,
            'res.partner', 'search', 
            [[['name', '=', 'Ibu Siti Aminah']]],
            {'limit': 1})
            
        donor_3_ids = models.execute_kw(db, uid, password,
            'res.partner', 'search', 
            [[['name', '=', 'PT. Maju Jaya Abadi']]],
            {'limit': 1})

        # Cari vendor
        vendor_1_ids = models.execute_kw(db, uid, password,
            'res.partner', 'search', 
            [[['name', '=', 'CV. Pembangunan Umat']]],
            {'limit': 1})

        # Cari akun yang diperlukan
        account_distribusi_zakat_ids = models.execute_kw(db, uid, password,
            'account.account', 'search', 
            [[['code', '=', '210001']]],
            {'limit': 1})
            
        account_cash_amanah_ids = models.execute_kw(db, uid, password,
            'account.account', 'search', 
            [[['code', '=', '110002']]],
            {'limit': 1})
            
        account_bank_amanah_ids = models.execute_kw(db, uid, password,
            'account.account', 'search', 
            [[['code', '=', '110003']]],
            {'limit': 1})
            
        account_distribusi_infak_ids = models.execute_kw(db, uid, password,
            'account.account', 'search', 
            [[['code', '=', '220001']]],
            {'limit': 1})
            
        account_distribusi_shodaqoh_ids = models.execute_kw(db, uid, password,
            'account.account', 'search', 
            [[['code', '=', '230001']]],
            {'limit': 1})
            
        account_beban_distribusi_zakat_ids = models.execute_kw(db, uid, password,
            'account.account', 'search', 
            [[['code', '=', '500001']]],
            {'limit': 1})
            
        account_bank_amil_ids = models.execute_kw(db, uid, password,
            'account.account', 'search', 
            [[['code', '=', '100002']]],
            {'limit': 1})

        # Cari jurnal yang diperlukan
        journal_amanah_cash_ids = models.execute_kw(db, uid, password,
            'account.journal', 'search', 
            [[['code', '=', 'AAC']]],
            {'limit': 1})
            
        journal_amanah_bank_ids = models.execute_kw(db, uid, password,
            'account.journal', 'search', 
            [[['code', '=', 'AAB']]],
            {'limit': 1})
            
        journal_ops_bank_ids = models.execute_kw(db, uid, password,
            'account.journal', 'search', 
            [[['code', '=', 'OAB']]],
            {'limit': 1})

        # 1. Buat invoice untuk Zakat Donation
        if donor_1_ids and account_distribusi_zakat_ids and account_cash_amanah_ids and journal_amanah_cash_ids:
            zakat_invoice_id = models.execute_kw(db, uid, password, 'account.move', 'create', [{
                'name': 'RCT/ZIS/ZAKAT/001',
                'move_type': 'entry',
                'partner_id': donor_1_ids[0],
                'date': '2025-12-20',
                'currency_id': 13,  # ID untuk IDR
                'journal_id': journal_amanah_cash_ids[0],
                'ref': 'Zakat Donation Receipt',
                'narration': 'Zakat received from donor as amanah (trust) to be distributed according to PSAK 409 standards. This is not organizational income.'
            }])

            # Buat jurnal entry untuk invoice zakat
            models.execute_kw(db, uid, password, 'account.move.line', 'create', [{
                'name': 'Zakat Donation',
                'move_id': zakat_invoice_id,
                'account_id': account_distribusi_zakat_ids[0],
                'debit': 2000000,
                'credit': 0,
            }])

            models.execute_kw(db, uid, password, 'account.move.line', 'create', [{
                'name': 'Cash Receipt for Zakat',
                'move_id': zakat_invoice_id,
                'account_id': account_cash_amanah_ids[0],
                'debit': 0,
                'credit': 2000000,
            }])

            print(f"Invoice Zakat created: ID {zakat_invoice_id}")

        # 2. Buat invoice untuk Infak Donation
        if donor_2_ids and account_distribusi_infak_ids and account_bank_amanah_ids and journal_amanah_bank_ids:
            infak_invoice_id = models.execute_kw(db, uid, password, 'account.move', 'create', [{
                'name': 'RCT/ZIS/INFAK/001',
                'move_type': 'entry',
                'partner_id': donor_2_ids[0],
                'date': '2025-12-22',
                'currency_id': 13,  # ID untuk IDR
                'journal_id': journal_amanah_bank_ids[0],
                'ref': 'Infak Donation Receipt',
                'narration': 'Infak received from donor as amanah (trust) to be distributed according to PSAK 409 standards. This is not organizational income.'
            }])

            # Buat jurnal entry untuk invoice infak
            models.execute_kw(db, uid, password, 'account.move.line', 'create', [{
                'name': 'Infak Donation',
                'move_id': infak_invoice_id,
                'account_id': account_distribusi_infak_ids[0],
                'debit': 5000000,
                'credit': 0,
            }])

            models.execute_kw(db, uid, password, 'account.move.line', 'create', [{
                'name': 'Bank Receipt for Infak',
                'move_id': infak_invoice_id,
                'account_id': account_bank_amanah_ids[0],
                'debit': 0,
                'credit': 5000000,
            }])

            print(f"Invoice Infak created: ID {infak_invoice_id}")

        # 3. Buat invoice untuk Shodaqoh Donation
        if donor_3_ids and account_distribusi_shodaqoh_ids and account_cash_amanah_ids and journal_amanah_cash_ids:
            shodaqoh_invoice_id = models.execute_kw(db, uid, password, 'account.move', 'create', [{
                'name': 'RCT/ZIS/SHODAQOH/001',
                'move_type': 'entry',
                'partner_id': donor_3_ids[0],
                'date': '2025-12-25',
                'currency_id': 13,  # ID untuk IDR
                'journal_id': journal_amanah_cash_ids[0],
                'ref': 'Shodaqoh Donation Receipt',
                'narration': 'Shodaqoh received from donor as amanah (trust) to be distributed according to PSAK 409 standards. This is not organizational income.'
            }])

            # Buat jurnal entry untuk invoice shodaqoh
            models.execute_kw(db, uid, password, 'account.move.line', 'create', [{
                'name': 'Shodaqoh Donation',
                'move_id': shodaqoh_invoice_id,
                'account_id': account_distribusi_shodaqoh_ids[0],
                'debit': 1500000,
                'credit': 0,
            }])

            models.execute_kw(db, uid, password, 'account.move.line', 'create', [{
                'name': 'Cash Receipt for Shodaqoh',
                'move_id': shodaqoh_invoice_id,
                'account_id': account_cash_amanah_ids[0],
                'debit': 0,
                'credit': 1500000,
            }])

            print(f"Invoice Shodaqoh created: ID {shodaqoh_invoice_id}")

        # 4. Buat vendor bill untuk Transportation Cost
        if vendor_1_ids and account_beban_distribusi_zakat_ids and account_bank_amil_ids and journal_ops_bank_ids:
            transport_bill_id = models.execute_kw(db, uid, password, 'account.move', 'create', [{
                'name': 'ENT/ZIS/TRANS/001',
                'move_type': 'entry',
                'partner_id': vendor_1_ids[0],
                'date': '2025-12-25',
                'currency_id': 13,  # ID untuk IDR
                'journal_id': journal_ops_bank_ids[0],
                'ref': 'Zakat Distribution Transportation',
                'narration': 'Transportation cost for distributing zakat to recipients. This is an operational expense, not a reduction of amanah funds.'
            }])

            # Buat jurnal entry untuk vendor bill transport
            models.execute_kw(db, uid, password, 'account.move.line', 'create', [{
                'name': 'Transportation Cost for Zakat Distribution',
                'move_id': transport_bill_id,
                'account_id': account_beban_distribusi_zakat_ids[0],
                'debit': 500000,
                'credit': 0,
            }])

            models.execute_kw(db, uid, password, 'account.move.line', 'create', [{
                'name': 'Bank Payment for Transportation',
                'move_id': transport_bill_id,
                'account_id': account_bank_amil_ids[0],
                'debit': 0,
                'credit': 500000,
            }])

            print(f"Vendor Bill Transport created: ID {transport_bill_id}")

        # 5. Buat vendor bill untuk Administrative Cost
        if vendor_1_ids and account_beban_distribusi_zakat_ids and account_bank_amil_ids and journal_ops_bank_ids:
            admin_bill_id = models.execute_kw(db, uid, password, 'account.move', 'create', [{
                'name': 'ENT/ZIS/ADMIN/001',
                'move_type': 'entry',
                'partner_id': vendor_1_ids[0],
                'date': '2025-12-26',
                'currency_id': 13,  # ID untuk IDR
                'journal_id': journal_ops_bank_ids[0],
                'ref': 'Zakat Distribution Administration',
                'narration': 'Administrative cost for distributing zakat to recipients. This is an operational expense, not a reduction of amanah funds.'
            }])

            # Buat jurnal entry untuk vendor bill admin
            models.execute_kw(db, uid, password, 'account.move.line', 'create', [{
                'name': 'Administrative Cost for Zakat Distribution',
                'move_id': admin_bill_id,
                'account_id': account_beban_distribusi_zakat_ids[0],
                'debit': 300000,
                'credit': 0,
            }])

            models.execute_kw(db, uid, password, 'account.move.line', 'create', [{
                'name': 'Bank Payment for Administration',
                'move_id': admin_bill_id,
                'account_id': account_bank_amil_ids[0],
                'debit': 0,
                'credit': 300000,
            }])

            print(f"Vendor Bill Admin created: ID {admin_bill_id}")

        print("\nAll invoices and vendor bills have been created successfully!")
        print("Please note that you need to post these entries manually in the Odoo interface.")
        
    except Exception as e:
        print(f"Error occurred: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    create_zis_invoices_and_bills_manually()