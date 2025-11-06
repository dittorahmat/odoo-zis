# Modul ZIS (Zakat, Infak, Shodaqoh) untuk Odoo

## 1. Gambaran Umum
Platform crowdfunding khusus untuk pengumpulan dan penyaluran dana ZIS (Zakat, Infak, Shodaqoh) menggunakan Odoo 19 dengan Docker. Sistem ini memungkinkan pembuatan kampanye ZIS, donasi online, dan pelaporan transparan.

## 2. Struktur Modul
```
addons/zis_crowdfunding/
├── __init__.py
├── __manifest__.py
├── README.rst
├── models/
│   ├── __init__.py
│   ├── zis_campaign.py
│   ├── zis_donation.py
│   ├── zis_distribution.py
│   └── zis_category.py
├── controllers/
│   ├── __init__.py
│   └── main.py
├── views/
│   ├── assets.xml
│   ├── zis_campaign_views.xml
│   ├── zis_campaign_donations_view.xml (dihapus karena konflik validasi)
│   ├── zis_donation_views.xml
│   ├── zis_distribution_views.xml
│   ├── zis_category_views.xml
│   ├── zis_website_templates.xml
│   └── zis_menu.xml
├── static/
│   └── src/
│       ├── scss/
│       │   └── zis_styles.scss
│       └── js/
│           └── zis_scripts.js
├── data/
│   └── zis_demo_data.xml
└── security/
    ├── ir.model.access.csv
    └── zis_security.xml
```

## 3. Detail Implementasi

### 3.1 `__manifest__.py`
```python
{
    'name': 'ZIS Crowdfunding',
    'version': '1.0',
    'category': 'Crowdfunding',
    'summary': 'Platform ZIS (Zakat, Infak, Shodaqoh)',
    'depends': ['base', 'website'],
    'data': [
        'security/ir.model.access.csv',
        'views/zis_menu.xml',
        'views/zis_campaign_views.xml',
        'views/zis_donation_views.xml',
        'views/zis_distribution_views.xml',
        'views/zis_category_views.xml',
        'views/zis_website_templates.xml',
    ],
    'demo': [
        'data/zis_demo_data.xml',
    ],
    'installable': True,
    'application': True,
}
```

### 3.2 `models/zis_campaign.py`
```python
from odoo import models, fields, api

class ZISCampaign(models.Model):
    _name = 'zis.campaign'
    _description = 'ZIS Campaign'

    name = fields.Char(string='Nama Kampanye', required=True)
    zis_type = fields.Selection([
        ('zakat', 'Zakat'),
        ('infaq', 'Infaq'),
        ('shodaqoh', 'Shodaqoh')
    ], string='Jenis ZIS', required=True)
    
    target_amount = fields.Float(string='Target Dana', required=True)
    collected_amount = fields.Float(string='Terkumpul', compute='_compute_collected')
    category_id = fields.Many2one('zis.category', string='Kategori Mustahiq')
    
    # One2many field to link donations to this campaign
    zis_donation_ids = fields.One2many(
        'zis.donation', 'campaign_id', string='Donasi ZIS'
    )
    
    description = fields.Text(string='Deskripsi')
    start_date = fields.Date(string='Tanggal Mulai')
    end_date = fields.Date(string='Tanggal Berakhir')
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('open', 'Dibuka'),
        ('close', 'Ditutup'),
        ('cancel', 'Dibatalkan')
    ], string='Status', default='draft')

    @api.depends('zis_donation_ids.amount')
    def _compute_collected(self):
        for campaign in self:
            campaign.collected_amount = sum(donation.amount for donation in campaign.zis_donation_ids)
```

### 3.3 `models/zis_donation.py`
```python
from odoo import models, fields

class ZISDonation(models.Model):
    _name = 'zis.donation'
    _description = 'ZIS Donation'

    campaign_id = fields.Many2one('zis.campaign', string='Kampanye ZIS', ondelete='cascade')
    donator_name = fields.Char(string='Nama Donatur')
    amount = fields.Float(string='Nominal')
    donation_type = fields.Selection([
        ('zakat', 'Zakat'),
        ('infaq', 'Infaq'),
        ('shodaqoh', 'Shodaqoh')
    ], string='Jenis ZIS')
```

### 3.4 `models/zis_distribution.py`
```python
from odoo import models, fields

class ZISDistribution(models.Model):
    _name = 'zis.distribution'
    _description = 'ZIS Distribution'

    name = fields.Char(string='Nama Penyaluran', required=True)
    distribution_type = fields.Selection([
        ('zakat', 'Zakat'),
        ('infaq', 'Infaq'),
        ('shodaqoh', 'Shodaqoh')
    ], string='Jenis ZIS', required=True)
    amount = fields.Float(string='Nominal')
    recipient = fields.Char(string='Penerima')
    distribution_date = fields.Date(string='Tanggal Penyaluran')
    campaign_id = fields.Many2one('zis.campaign', string='Kampanye Terkait')
    category_id = fields.Many2one('zis.category', string='Kategori Mustahiq')
    notes = fields.Text(string='Catatan')
```

### 3.5 `views/zis_website_templates.xml`
```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Website page for ZIS campaigns -->
    <template id="zis_campaign_page">
        <t t-call="website.layout">
            <div class="oe_structure"/>
            <div class="container mt-5">
                <h1 class="text-center mb-5">Kampanye ZIS Terbaru</h1>
                <div class="row">
                    <t t-foreach="campaigns" t-as="campaign">
                        <div class="col-md-4 mb-4">
                            <div class="card h-100">
                                <div class="card-body d-flex flex-column">
                                    <h5 class="card-title"><t t-esc="campaign.name"/></h5>
                                    <p class="card-text">
                                        <span t-if="campaign.zis_type == 'zakat'">Zakat</span>
                                        <span t-if="campaign.zis_type == 'infaq'">Infaq</span>
                                        <span t-if="campaign.zis_type == 'shodaqoh'">Shodaqoh</span>
                                    </p>
                                    <div class="mt-2">
                                        <div class="progress mb-2">
                                            <div class="progress-bar" role="progressbar" 
                                                 t-att-style="campaign.target_amount and 'width: '+ str(int((campaign.collected_amount/campaign.target_amount)*100)) +'%' or 'width: 0%'"
                                                 t-att-aria-valuenow="campaign.target_amount and int((campaign.collected_amount/campaign.target_amount)*100) or 0" 
                                                 aria-valuemin="0" aria-valuemax="100">
                                                <t t-esc="campaign.target_amount and int((campaign.collected_amount/campaign.target_amount)*100) or 0"/>%
                                            </div>
                                        </div>
                                        <div class="d-flex justify-content-between">
                                            <small>Terkumpul: <t t-esc="campaign.collected_amount"/></small>
                                            <small>Target: <t t-esc="campaign.target_amount"/></small>
                                        </div>
                                    </div>
                                    <a t-att-href="'/donasi/'+str(campaign.id)" class="btn btn-primary mt-auto">Donasi Sekarang</a>
                                </div>
                            </div>
                        </div>
                    </t>
                </div>
            </div>
            <div class="oe_structure"/>
        </t>
    </template>

    <!-- Donation form page -->
    <template id="zis_donation_form" name="ZIS Donation Form">
        <t t-call="website.layout">
            <div class="oe_structure"/>
            <div class="container mt-5">
                <h2 class="text-center mb-4">Form Donasi ZIS</h2>
                <div class="row justify-content-center">
                    <div class="col-md-6">
                        <form action="/submit-donation" method="post">
                            <input type="hidden" name="csrf_token" t-att-value="request.csrf_token()"/>
                            <input type="hidden" name="campaign_id" t-att-value="campaign.id"/>
                            
                            <div class="form-group mb-3">
                                <label for="donator_name">Nama Donatur</label>
                                <input type="text" class="form-control" id="donator_name" name="donator_name" required="required"/>
                            </div>
                            
                            <div class="form-group mb-3">
                                <label for="donation_type">Jenis ZIS</label>
                                <select class="form-control" id="donation_type" name="donation_type" required="required">
                                    <option value="zakat">Zakat</option>
                                    <option value="infaq">Infaq</option>
                                    <option value="shodaqoh">Shodaqoh</option>
                                </select>
                            </div>
                            
                            <div class="form-group mb-3">
                                <label for="amount">Nominal Donasi</label>
                                <input type="number" class="form-control" id="amount" name="amount" min="1000" step="1000" required="required"/>
                            </div>
                            
                            <div class="form-group mb-4">
                                <label>Kampanye: <t t-esc="campaign.name"/></label>
                            </div>
                            
                            <button type="submit" class="btn btn-success btn-block">Donasi Sekarang</button>
                        </form>
                    </div>
                </div>
            </div>
            <div class="oe_structure"/>
        </t>
    </template>
</odoo>
```

## 4. Fitur Utama
1. Kampanye ZIS dengan target dana
2. Sistem donasi online
3. Klasifikasi jenis ZIS (zakat, infaq, shodaqoh)
4. Penyaluran dana ke mustahiq
5. Dashboard untuk pengelola ZIS
6. Laporan keuangan ZIS
7. Transparansi penyaluran dana
8. Integrasi dengan website untuk tampilan depan

## 5. Panduan Penggunaan

### 5.1 Menambahkan Kampanye Baru
1. Buka menu "ZIS Management" > "Campaigns" > "ZIS Campaigns"
2. Klik "Create" untuk membuat kampanye baru
3. Masukkan informasi:
   - Nama Kampanye
   - Jenis ZIS (Zakat, Infaq, Shodaqoh)
   - Target Dana
   - Kategori Mustahiq
   - Tanggal Mulai dan Berakhir (opsional)
   - Deskripsi kampanye
4. Atur Status ke "Dibuka" (open) agar bisa menerima donasi
5. Simpan kampanye

### 5.2 Mengakses Halaman Website
1. Kunjungi halaman website di `/zis-campaigns`
2. Semua kampanye yang statusnya "Dibuka" akan ditampilkan
3. Donatur bisa melihat progres terkumpul dari target dana
4. Klik tombol "Donasi Sekarang" di setiap kampanye untuk membuka form donasi

### 5.3 Proses Donasi
1. Donatur mengakses halaman form donasi dari website
2. Mengisi:
   - Nama Donatur
   - Jenis ZIS (Zakat, Infaq, Shodaqoh)
   - Nominal Donasi
3. Submit donasi

### 5.4 Penyaluran Dana
1. Gunakan menu "ZIS Management" > "Distributions" untuk menyalurkan dana
2. Buat entri penyaluran baru dengan informasi:
   - Nama Penyaluran
   - Jenis ZIS
   - Nominal
   - Penerima
   - Tanggal Penyaluran
   - Kampanye Terkait
   - Kategori Mustahiq
   - Catatan

## 6. Perubahan Penting Dari Rencana Awal
- Mengganti model `zis.campaign` dari inherit dari `crm.lead` menjadi model independen
- Mengganti semua view `<tree>` menjadi `<list>` untuk kompatibilitas Odoo 19
- Menghapus file `zis_campaign_donations_view.xml` karena menyebabkan error validasi view inheritance
- Menghapus inheritance menu website karena menyebabkan error xpath
- Mengganti field Monetary ke Float untuk menghindari kompleksitas currency
- Membatasi dependensi hanya ke `base` dan `website`
- Menambahkan field image upload untuk kampanye ZIS
- Menghapus file sample data dan data demo yang tidak digunakan
- Memperbaiki form donasi untuk menampilkan judul, gambar, dan deskripsi kampanye
- Menambahkan CSS dan JavaScript kustom untuk tampilan lebih menarik
- Menambahkan efek animasi pada angka dan progress bar
- Membuat tampilan lebih modern dan profesional

## 7. Fitur Syariah
- Validasi penyaluran sesuai kategori mustahiq
- Klasifikasi jenis ZIS (zakat, infaq, shodaqoh)
- Transparansi dan pelaporan dana sesuai syariah