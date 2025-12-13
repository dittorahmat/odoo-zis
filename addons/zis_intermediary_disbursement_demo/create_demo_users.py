# -*- coding: utf-8 -*-
from odoo import api, SUPERUSER_ID
from odoo.exceptions import ValidationError

def create_demo_users(env):
    print("Creating demo users for ZIS Intermediary Disbursement...")

    # Mendapatkan grup hak akses
    try:
        zis_user_group = env.ref('zis_intermediary_disbursement.group_zis_intermediary_user')
        zis_approver_group = env.ref('zis_intermediary_disbursement.group_zis_intermediary_approver')
        zis_manager_group = env.ref('zis_intermediary_disbursement.group_zis_intermediary_manager')
    except ValueError:
        print("Warning: One or more required groups not found. Creating users with default access.")
        zis_user_group = env.ref('base.group_user')
        zis_approver_group = env.ref('base.group_user')
        zis_manager_group = env.ref('base.group_user')

    # Cek apakah user sudah ada
    demo_user = env['res.users'].search([('login', '=', 'ahmad@zis_demo.local')], limit=1)
    demo_approver = env['res.users'].search([('login', '=', 'siti@zis_demo.local')], limit=1)
    demo_manager = env['res.users'].search([('login', '=', 'budi@zis_demo.local')], limit=1)

    # Buat atau update user demo untuk ZIS User
    if not demo_user:
        demo_user = env['res.users'].create({
            'name': 'Ahmad Zakat',
            'login': 'ahmad@zis_demo.local',
            'email': 'ahmad@zis_demo.local',
            'company_id': 1,  # Assuming main company
            'company_ids': [(4, 1)],
            'password': 'ahmad123',
        })
    # Pastikan grup sudah benar
    demo_user.write({'group_ids': [(4, zis_user_group.id)]})

    # Buat atau update user demo untuk ZIS Approver
    if not demo_approver:
        demo_approver = env['res.users'].create({
            'name': 'Siti Approval',
            'login': 'siti@zis_demo.local',
            'email': 'siti@zis_demo.local',
            'company_id': 1,  # Assuming main company
            'company_ids': [(4, 1)],
            'password': 'siti123',
        })
    # Pastikan grup sudah benar
    demo_approver.write({'group_ids': [(4, zis_approver_group.id)]})

    # Buat atau update user demo untuk ZIS Manager
    if not demo_manager:
        demo_manager = env['res.users'].create({
            'name': 'Budi Manager',
            'login': 'budi@zis_demo.local',
            'email': 'budi@zis_demo.local',
            'company_id': 1,  # Assuming main company
            'company_ids': [(4, 1)],
            'password': 'budi123',
        })
    # Pastikan grup sudah benar
    demo_manager.write({'group_ids': [(4, zis_manager_group.id)]})

    print(f"Created demo users:")
    print(f"- ZIS User: {demo_user.name} ({demo_user.login})")
    print(f"- ZIS Approver: {demo_approver.name} ({demo_approver.login})")
    print(f"- ZIS Manager: {demo_manager.name} ({demo_manager.login})")

    print("Demo users setup completed successfully!")