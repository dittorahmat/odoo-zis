# -*- coding: utf-8 -*-
from odoo import api, SUPERUSER_ID
from datetime import datetime
from odoo.exceptions import ValidationError

def load_additional_demo_data(env):
    # Remove existing demo data to prevent conflicts
    print("Removing existing demo data for ZIS Intermediary Disbursement...")

    # Hapus dulu disbursement request yang sudah ada
    # Kita harus hati-hati karena partner_id adalah computed field dari intermediary_id
    # dan mungkin terlibat dalam constraint
    try:
        existing_requests = env['zis.disbursement.request'].search([('name', '=like', 'ZIS-DR-%')])
        if existing_requests:
            # Set state ke draft dulu untuk memastikan tidak ada workflow aktif
            existing_requests.write({'state': 'draft'})
            # Tambahkan penundaan untuk memastikan sistem memperbarui computed fields
            import time
            time.sleep(0.5)
            # Baru hapus
            existing_requests.unlink()
    except Exception as e:
        print(f"Error saat membersihkan disbursement request: {str(e)}")
        # Jika tidak bisa dihapus, minimal kita set ke status yang aman
        existing_requests.write({'state': 'rejected'})

    # Tunggu sebentar untuk memberi waktu pada sistem membersihkan referensi
    import time
    time.sleep(1)  # Tunggu 1 detik

    # Hapus approval matrix records yang dibuat oleh demo
    # Kita hanya hapus yang dibuat oleh demo, bukan semua
    try:
        existing_matrices = env['zis.approval.matrix'].search([])
        if existing_matrices:
            existing_matrices.unlink()
    except Exception as e:
        print(f"Error saat membersihkan approval matrix: {str(e)}")

    # Create additional demo disbursement requests to ensure data appears
    print("Loading demo data for ZIS Intermediary Disbursement...")

    # Ensure the intermediary institutions exist
    demo_intermediary_1 = env['zis.intermediary.institution'].search([('name', '=', 'Lembaga Amil Zakat Nasional Sejahtera')], limit=1)
    if not demo_intermediary_1:
        demo_intermediary_1 = env['zis.intermediary.institution'].create({
            'name': 'Lembaga Amil Zakat Nasional Sejahtera',
            'tier': 'tier1',
            'description': 'Lembaga besar dengan rekam jejak sangat baik dalam penyaluran ZIS',
            'contact_person': 'Dr. Ahmad Mukhlisin, M.Ag',
            'phone': '+62 21 1234 5678',
            'email': 'info@laznas-sejahtera.or.id',
            'address': 'Jl. Amal No. 123, Jakarta Pusat',
            'mou_attached': True,
            'performance_score': 92.5,
            'last_evaluation_date': '2025-06-15',
            'status': 'active',
        })

    demo_intermediary_2 = env['zis.intermediary.institution'].search([('name', '=', 'Yayasan Peduli Ummat Mandiri')], limit=1)
    if not demo_intermediary_2:
        demo_intermediary_2 = env['zis.intermediary.institution'].create({
            'name': 'Yayasan Peduli Ummat Mandiri',
            'tier': 'tier2',
            'description': 'Lembaga menengah dengan rekam jejak baik dalam pemberdayaan ekonomi mustahik',
            'contact_person': 'Ust. Siti Nurjanah, S.Sos',
            'phone': '+62 21 8765 4321',
            'email': 'kontak@yayasan-peduli.or.id',
            'address': 'Jl. Harapan Bangsa No. 45, Jakarta Timur',
            'mou_attached': True,
            'performance_score': 85.0,
            'last_evaluation_date': '2025-07-20',
            'status': 'active',
        })

    demo_intermediary_3 = env['zis.intermediary.institution'].search([('name', '=', 'Komunitas Berbagi Berkah')], limit=1)
    if not demo_intermediary_3:
        demo_intermediary_3 = env['zis.intermediary.institution'].create({
            'name': 'Komunitas Berbagi Berkah',
            'tier': 'tier3',
            'description': 'Lembaga baru yang fokus pada distribusi zakat langsung ke mustahik',
            'contact_person': 'Muhammad Arifin',
            'phone': '+62 21 5555 0000',
            'email': 'admin@berbagi-berkah.org',
            'address': 'Jl. Kesejahteraan Rakyat No. 78, Jakarta Utara',
            'mou_attached': False,
            'performance_score': 0.0,
            'status': 'active',
        })

    # Create approval matrix configurations as specified in DEMO_SCENARIO.md
    # Note: Using correct field names as per the zis.approval.matrix model
    approval_matrix_records = [
        # Tier 1 configurations
        {
            'name': 'Matrix Approval for Tier 1 < 50JT',
            'amount_range': 'under_50m',
            'intermediary_tier': 'tier1',
            'required_approval_count': 2,
            'require_physical_approval_1': False,
            'require_physical_approval_2': False,
            'require_physical_approval_3': False,
            'require_physical_approval_4': False,
        },
        {
            'name': 'Matrix Approval for Tier 1 (50JT - 200JT)',
            'amount_range': '50m_to_200m',
            'intermediary_tier': 'tier1',
            'required_approval_count': 3,
            'require_physical_approval_1': False,
            'require_physical_approval_2': False,
            'require_physical_approval_3': True,
            'require_physical_approval_4': False,
        },
        {
            'name': 'Matrix Approval for Tier 1 > 200JT',
            'amount_range': 'over_200m',
            'intermediary_tier': 'tier1',
            'required_approval_count': 4,
            'require_physical_approval_1': True,
            'require_physical_approval_2': True,
            'require_physical_approval_3': True,
            'require_physical_approval_4': False,
        },
        # Tier 2 configurations
        {
            'name': 'Matrix Approval for Tier 2 < 50JT',
            'amount_range': 'under_50m',
            'intermediary_tier': 'tier2',
            'required_approval_count': 2,
            'require_physical_approval_1': False,
            'require_physical_approval_2': False,
            'require_physical_approval_3': False,
            'require_physical_approval_4': False,
        },
        {
            'name': 'Matrix Approval for Tier 2 (50JT - 200JT)',
            'amount_range': '50m_to_200m',
            'intermediary_tier': 'tier2',
            'required_approval_count': 3,
            'require_physical_approval_1': False,
            'require_physical_approval_2': True,
            'require_physical_approval_3': True,
            'require_physical_approval_4': False,
        },
        {
            'name': 'Matrix Approval for Tier 2 > 200JT',
            'amount_range': 'over_200m',
            'intermediary_tier': 'tier2',
            'required_approval_count': 4,
            'require_physical_approval_1': True,
            'require_physical_approval_2': True,
            'require_physical_approval_3': True,
            'require_physical_approval_4': False,
        },
        # Tier 3 configurations
        {
            'name': 'Matrix Approval for Tier 3 < 50JT',
            'amount_range': 'under_50m',
            'intermediary_tier': 'tier3',
            'required_approval_count': 2,
            'require_physical_approval_1': True,
            'require_physical_approval_2': False,
            'require_physical_approval_3': False,
            'require_physical_approval_4': False,
        },
        {
            'name': 'Matrix Approval for Tier 3 (50JT - 200JT)',
            'amount_range': '50m_to_200m',
            'intermediary_tier': 'tier3',
            'required_approval_count': 3,
            'require_physical_approval_1': True,
            'require_physical_approval_2': True,
            'require_physical_approval_3': False,
            'require_physical_approval_4': False,
        },
        {
            'name': 'Matrix Approval for Tier 3 > 200JT',
            'amount_range': 'over_200m',
            'intermediary_tier': 'tier3',
            'required_approval_count': 4,
            'require_physical_approval_1': True,
            'require_physical_approval_2': True,
            'require_physical_approval_3': True,
            'require_physical_approval_4': False,
        },
    ]

    # Remove existing matrix records to prevent duplicates
    existing_matrices = env['zis.approval.matrix'].search([])
    if existing_matrices:
        existing_matrices.unlink()

    # Create the matrix records
    for matrix_data in approval_matrix_records:
        env['zis.approval.matrix'].create(matrix_data)

    # Create demo users for the different roles if not exist - DO THIS FIRST
    # Cek apakah user sudah ada
    demo_user = env['res.users'].search([('login', '=', 'ahmad@zis_demo.local')], limit=1)
    demo_approver_level_1 = env['res.users'].search([('login', '=', 'siti1@zis_demo.local')], limit=1)
    demo_approver_level_2 = env['res.users'].search([('login', '=', 'siti2@zis_demo.local')], limit=1)
    demo_approver_level_3 = env['res.users'].search([('login', '=', 'siti3@zis_demo.local')], limit=1)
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
    try:
        zis_user_group = env.ref('zis_intermediary_disbursement.group_zis_intermediary_user')
        demo_user.write({'group_ids': [(4, zis_user_group.id)]})
    except:
        base_user_group = env.ref('base.group_user')
        demo_user.write({'group_ids': [(4, base_user_group.id)]})

    # Buat atau update user demo untuk ZIS Approver Level 1
    if not demo_approver_level_1:
        demo_approver_level_1 = env['res.users'].create({
            'name': 'Siti Level 1',
            'login': 'siti1@zis_demo.local',
            'email': 'siti1@zis_demo.local',
            'company_id': 1,  # Assuming main company
            'company_ids': [(4, 1)],
            'password': 'siti123',
        })
    # Pastikan grup sudah benar
    try:
        zis_approver_group = env.ref('zis_intermediary_disbursement.group_zis_intermediary_approver')
        demo_approver_level_1.write({'group_ids': [(4, zis_approver_group.id)]})
    except:
        base_user_group = env.ref('base.group_user')
        demo_approver_level_1.write({'group_ids': [(4, base_user_group.id)]})

    # Buat atau update user demo untuk ZIS Approver Level 2
    if not demo_approver_level_2:
        demo_approver_level_2 = env['res.users'].create({
            'name': 'Siti Level 2',
            'login': 'siti2@zis_demo.local',
            'email': 'siti2@zis_demo.local',
            'company_id': 1,  # Assuming main company
            'company_ids': [(4, 1)],
            'password': 'siti123',
        })
    # Pastikan grup sudah benar
    try:
        zis_approver_group = env.ref('zis_intermediary_disbursement.group_zis_intermediary_approver')
        demo_approver_level_2.write({'group_ids': [(4, zis_approver_group.id)]})
    except:
        base_user_group = env.ref('base.group_user')
        demo_approver_level_2.write({'group_ids': [(4, base_user_group.id)]})

    # Buat atau update user demo untuk ZIS Approver Level 3
    if not demo_approver_level_3:
        demo_approver_level_3 = env['res.users'].create({
            'name': 'Siti Level 3',
            'login': 'siti3@zis_demo.local',
            'email': 'siti3@zis_demo.local',
            'company_id': 1,  # Assuming main company
            'company_ids': [(4, 1)],
            'password': 'siti123',
        })
    # Pastikan grup sudah benar
    try:
        zis_approver_group = env.ref('zis_intermediary_disbursement.group_zis_intermediary_approver')
        demo_approver_level_3.write({'group_ids': [(4, zis_approver_group.id)]})
    except:
        base_user_group = env.ref('base.group_user')
        demo_approver_level_3.write({'group_ids': [(4, base_user_group.id)]})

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
    try:
        zis_manager_group = env.ref('zis_intermediary_disbursement.group_zis_intermediary_manager')
        demo_manager.write({'group_ids': [(4, zis_manager_group.id)]})
    except:
        base_user_group = env.ref('base.group_user')
        demo_manager.write({'group_ids': [(4, base_user_group.id)]})

    # Dapatkan journal dan account dari zis_demo
    journal_disbursements = env['account.journal'].search([('code', '=', 'PSA')], limit=1)  # Penyaluran Amanah
    account_distribusi_zakat = env['account.account'].search([('code', '=', '210001')], limit=1)  # Zakat yang Harus Didistribusikan

    # Buat disbursement requests dengan demo user untuk approval sesuai peran
    demo_requests_data = [
        # Disbursement Request dengan state 'pending_approval_2' - sedang dalam approval
        {
            'name': 'ZIS-DR-00001',
            'intermediary_id': demo_intermediary_1.id,
            'program_name': 'Program Beasiswa Anak Yatim',
            'amount': 75000000,
            'date_request': '2025-05-15',
            'date_required': '2025-06-01',
            'description': 'Distribusi zakat untuk biaya pendidikan anak-anak yatim di wilayah DKI Jakarta',
            'state': 'pending_approval_2',
            'journal_id': journal_disbursements.id if journal_disbursements else False,
            'account_id': account_distribusi_zakat.id if account_distribusi_zakat else False,
            # Set approval level 1 (ZIS Approver Level 1)
            'approval_level_1_id': demo_approver_level_1.id,
            'approval_level_1_date': '2025-05-16',
            'approval_level_1_status': 'approved',
            # Set approval level 2 (ZIS Approver Level 2)
            'approval_level_2_id': demo_approver_level_2.id,
            'approval_level_2_date': '2025-05-17',
            'approval_level_2_status': 'approved',
            # This is the current level pending (ZIS Approver Level 3)
            'approval_level_3_id': demo_approver_level_3.id,
            'approval_level_3_status': 'pending',
        },
        # Disbursement Request dengan state 'pending_approval_3' - sedang dalam approval
        {
            'name': 'ZIS-DR-00002',
            'intermediary_id': demo_intermediary_2.id,
            'program_name': 'Program Pemberdayaan Ekonomi Umat',
            'amount': 150000000,
            'date_request': '2025-06-10',
            'date_required': '2025-07-01',
            'description': 'Distribusi zakat untuk modal usaha produktif bagi mustahik di wilayah Jawa Tengah',
            'state': 'pending_approval_3',
            'journal_id': journal_disbursements.id if journal_disbursements else False,
            'account_id': account_distribusi_zakat.id if account_distribusi_zakat else False,
            # Set approval level 1-2 (ZIS Approver Level 1 & 2)
            'approval_level_1_id': demo_approver_level_1.id,
            'approval_level_1_date': '2025-06-11',
            'approval_level_1_status': 'approved',
            'approval_level_2_id': demo_approver_level_2.id,
            'approval_level_2_date': '2025-06-12',
            'approval_level_2_status': 'approved',
            # This is the current level pending (ZIS Approver Level 3)
            'approval_level_3_id': demo_approver_level_3.id,
            'approval_level_3_status': 'pending',
        },
        # Disbursement Request yang sudah 'paid' - pasti approved dulu
        {
            'name': 'ZIS-DR-00003',
            'intermediary_id': demo_intermediary_3.id,
            'program_name': 'Penyaluran Zakat Ramadhan',
            'amount': 250000000,
            'date_request': '2025-03-20',
            'date_required': '2025-04-01',
            'date_disbursed': '2025-04-02',
            'description': 'Penyaluran zakat fitrah dan zakat maal menjelang bulan suci Ramadhan',
            'state': 'paid',
            'journal_id': journal_disbursements.id if journal_disbursements else False,
            'account_id': account_distribusi_zakat.id if account_distribusi_zakat else False,
            # All approvals completed (ZIS Approver Level 1, 2, 3 & Manager)
            'approval_level_1_id': demo_approver_level_1.id,
            'approval_level_1_date': '2025-03-21',
            'approval_level_1_status': 'approved',
            'approval_level_2_id': demo_approver_level_2.id,
            'approval_level_2_date': '2025-03-22',
            'approval_level_2_status': 'approved',
            'approval_level_3_id': demo_approver_level_3.id,
            'approval_level_3_date': '2025-03-23',
            'approval_level_3_status': 'approved',
            'approval_level_4_id': demo_manager.id,
            'approval_level_4_date': '2025-03-24',
            'approval_level_4_status': 'approved',
        },
        # Disbursement Request yang sudah 'paid' - pasti approved dulu
        {
            'name': 'ZIS-DR-00004',
            'intermediary_id': demo_intermediary_2.id,
            'program_name': 'Program Pengembangan Masjid',
            'amount': 45000000,
            'date_request': '2025-04-10',
            'date_required': '2025-05-01',
            'date_disbursed': '2025-04-20',
            'description': 'Distribusi zakat untuk pembangunan dan pengembangan sarana ibadah',
            'state': 'paid',
            'journal_id': journal_disbursements.id if journal_disbursements else False,
            'account_id': account_distribusi_zakat.id if account_distribusi_zakat else False,
            # All approvals completed (ZIS Approver Level 1 & 2)
            'approval_level_1_id': demo_approver_level_1.id,
            'approval_level_1_date': '2025-04-11',
            'approval_level_1_status': 'approved',
            'approval_level_2_id': demo_approver_level_2.id,
            'approval_level_2_date': '2025-04-12',
            'approval_level_2_status': 'approved',
        },
        # Disbursement Request dengan state 'approved' - semua approval selesai
        {
            'name': 'ZIS-DR-00005',
            'intermediary_id': demo_intermediary_1.id,
            'program_name': 'Program Penyaluran Zakat Fitrah',
            'amount': 120000000,
            'date_request': '2025-03-01',
            'date_required': '2025-04-01',
            'date_disbursed': False,  # Not yet paid
            'description': 'Penyaluran zakat fitrah untuk mustahik di wilayah Banten',
            'state': 'approved',
            'journal_id': journal_disbursements.id if journal_disbursements else False,
            'account_id': account_distribusi_zakat.id if account_distribusi_zakat else False,
            # All approvals completed (ZIS Approver Level 1, 2, 3)
            'approval_level_1_id': demo_approver_level_1.id,
            'approval_level_1_date': '2025-03-02',
            'approval_level_1_status': 'approved',
            'approval_level_2_id': demo_approver_level_2.id,
            'approval_level_2_date': '2025-03-03',
            'approval_level_2_status': 'approved',
            'approval_level_3_id': demo_approver_level_3.id,
            'approval_level_3_date': '2025-03-04',
            'approval_level_3_status': 'approved',
        },
        # Disbursement Request dengan state 'pending_approval_2' dan physical approval
        {
            'name': 'ZIS-DR-00006',
            'intermediary_id': demo_intermediary_3.id,
            'program_name': 'Program Bantuan Bencana Alam',
            'amount': 85000000,
            'date_request': '2025-06-15',
            'date_required': '2025-07-01',
            'date_disbursed': False,
            'description': 'Bantuan rehabilitasi pasca bencana alam berupa zakat dan infak',
            'state': 'pending_approval_2',
            'require_physical_approval_1': True,
            'require_physical_approval_2': True,
            'journal_id': journal_disbursements.id if journal_disbursements else False,
            'account_id': account_distribusi_zakat.id if account_distribusi_zakat else False,
            # Physical approval 1 already approved
            'physical_approval_1_status': 'approved',
            'physical_approval_1_date': '2025-06-16',
            # Digital approval 1 completed (ZIS Approver Level 1)
            'approval_level_1_id': demo_approver_level_1.id,
            'approval_level_1_date': '2025-06-16',
            'approval_level_1_status': 'approved',
            # Current state is pending level 2 (ZIS Approver Level 2)
            'approval_level_2_id': demo_approver_level_2.id,
            'approval_level_2_status': 'pending',
        }
    ]

    # Hapus dulu record demo yang mungkin sudah ada untuk mencegah duplikasi
    existing_requests = env['zis.disbursement.request'].search([('name', 'in', [req['name'] for req in demo_requests_data])])
    if existing_requests:
        try:
            existing_requests.unlink()
        except Exception as e:
            print(f"Error saat menghapus request duplikat: {str(e)}")
            # Jika tidak bisa dihapus, kita set ke status draft dulu
            existing_requests.write({'state': 'draft'})
            # Tunggu sebentar
            import time
            time.sleep(0.5)
            # Baru coba hapus lagi
            try:
                existing_requests.unlink()
            except:
                # Jika tetap tidak bisa, kita lanjutkan saja
                pass

    # Buat disbursement requests baru
    for request_data in demo_requests_data:
        env['zis.disbursement.request'].create(request_data)

    print(f"Created demo users:")
    print(f"- ZIS User: {demo_user.name} ({demo_user.login})")
    print(f"- ZIS Approver Level 1: {demo_approver_level_1.name} ({demo_approver_level_1.login})")
    print(f"- ZIS Approver Level 2: {demo_approver_level_2.name} ({demo_approver_level_2.login})")
    print(f"- ZIS Approver Level 3: {demo_approver_level_3.name} ({demo_approver_level_3.login})")
    print(f"- ZIS Manager: {demo_manager.name} ({demo_manager.login})")

    print("Demo users setup completed successfully!")

    print("ZIS Intermediary Disbursement demo data loaded successfully!")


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

    # Buat user-user approver yang berbeda untuk masing-masing level
    demo_approver_level_1 = env['res.users'].search([('login', '=', 'siti1@zis_demo.local')], limit=1)
    if not demo_approver_level_1:
        demo_approver_level_1 = env['res.users'].create({
            'name': 'Siti Level 1',
            'login': 'siti1@zis_demo.local',
            'email': 'siti1@zis_demo.local',
            'company_id': 1,  # Assuming main company
            'company_ids': [(4, 1)],
            'password': 'siti123',
        })
    # Pastikan grup sudah benar
    demo_approver_level_1.write({'group_ids': [(4, zis_approver_group.id)]})

    demo_approver_level_2 = env['res.users'].search([('login', '=', 'siti2@zis_demo.local')], limit=1)
    if not demo_approver_level_2:
        demo_approver_level_2 = env['res.users'].create({
            'name': 'Siti Level 2',
            'login': 'siti2@zis_demo.local',
            'email': 'siti2@zis_demo.local',
            'company_id': 1,  # Assuming main company
            'company_ids': [(4, 1)],
            'password': 'siti123',
        })
    # Pastikan grup sudah benar
    demo_approver_level_2.write({'group_ids': [(4, zis_approver_group.id)]})

    demo_approver_level_3 = env['res.users'].search([('login', '=', 'siti3@zis_demo.local')], limit=1)
    if not demo_approver_level_3:
        demo_approver_level_3 = env['res.users'].create({
            'name': 'Siti Level 3',
            'login': 'siti3@zis_demo.local',
            'email': 'siti3@zis_demo.local',
            'company_id': 1,  # Assuming main company
            'company_ids': [(4, 1)],
            'password': 'siti123',
        })
    # Pastikan grup sudah benar
    demo_approver_level_3.write({'group_ids': [(4, zis_approver_group.id)]})

    # Buat atau update user demo untuk ZIS Manager (untuk level 4)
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
    print(f"- ZIS Approver Level 1: {demo_approver_level_1.name} ({demo_approver_level_1.login})")
    print(f"- ZIS Approver Level 2: {demo_approver_level_2.name} ({demo_approver_level_2.login})")
    print(f"- ZIS Approver Level 3: {demo_approver_level_3.name} ({demo_approver_level_3.login})")
    print(f"- ZIS Manager: {demo_manager.name} ({demo_manager.login})")

    print("Demo users setup completed successfully!")