# Panduan Operasional ZIS (Zakat, Infak, Shodaqoh) di Odoo

## Pendahuluan

Modul ZIS (Zakat, Infak, Shodaqoh) pada Odoo dirancang untuk membantu lembaga zakat dalam mengelola operasional pengumpulan dan penyaluran dana ZIS secara efektif dan transparan. Panduan ini akan menjelaskan secara rinci proses operasional ZIS dari tahap awal hingga penyaluran dana, dilengkapi dengan contoh praktis penggunaan modul ZIS di Odoo.

---

## 1. Dana Masuk (Pengumpulan ZIS)

### 1.1 Membuat Kampanye ZIS

Langkah pertama dalam pengumpulan dana ZIS adalah dengan membuat kampanye ZIS untuk menarik donasi dari masyarakat. Berikut ini langkah-langkahnya:

1. **Login ke Odoo** dengan akun administrator atau akun dengan hak akses ZIS Management
2. **Buka menu utama**: Pergi ke `ZIS Management` > `Campaigns` > `ZIS Campaigns` 
3. **Klik tombol "Create"** untuk membuat kampanye baru
4. **Isi informasi kampanye** berikut:
   - **Nama Kampanye**: Nama dari kampanye ZIS (contoh: "Zakat Produktif untuk Petani")
   - **Jenis ZIS**: Pilih jenis ZIS yaitu Zakat, Infaq, atau Shodaqoh
   - **Target Dana**: Jumlah dana yang ingin dikumpulkan
   - **Kategori Mustahiq**: Kategori penerima manfaat dari kampanye ini
   - **Deskripsi**: Penjelasan lengkap tentang tujuan kampanye
   - **Tanggal Mulai dan Berakhir (opsional)**: Tanggal kampanye aktif
5. **Atur Status**: Ubah status dari "Draft" menjadi "Dibuka" agar kampanye bisa menerima donasi
6. **Klik "Save"** untuk menyimpan kampanye

**Contoh Praktis berdasarkan implementasi modul ZIS:**
- Model `zis.campaign` memiliki field `zis_type` dengan pilihan ('zakat', 'infaq', 'shodaqoh')
- Field `collected_amount` dihitung otomatis berdasarkan total donasi terkait
- Status kampanye dapat berupa ('draft', 'open', 'close', 'cancel')
- Kampanye memiliki relasi One2many dengan model `zis.donation` melalui field `zis_donation_ids`

### 1.2 Menerima Donasi dari Donatur

Setelah kampanye dibuka, donasi bisa masuk melalui dua cara: dari website publik atau dari sistem internal Odoo.

#### Melalui Website Publik:
1. **Donatur mengakses halaman website**: `/zis-campaigns`
2. **Donatur memilih kampanye** yang ingin didukung
3. **Donatur mengisi form donasi** dengan:
   - Nama Donatur
   - Jenis ZIS
   - Nominal Donasi
4. **Donasi diproses** dan akan muncul di sistem Odoo

**Template website yang digunakan:**
- Template `zis_campaign_page` menampilkan daftar kampanye aktif
- Template `zis_donation_form` menyediakan form donasi untuk pengunjung website
- Progres donasi ditampilkan dalam bentuk progress bar yang dihitung otomatis

#### Melalui Sistem Internal:
1. **Buka menu**: `ZIS Management` > `Donations` > `ZIS Donations`
2. **Klik "Create"** untuk membuat entri donasi baru
3. **Pilih kampanye ZIS** yang ingin dituju
4. **Isi informasi donasi**:
   - Nama Donatur
   - Jenis ZIS (Zakat, Infaq, Shodaqoh)
   - Nominal Donasi
5. **Simpan entri donasi**

**Model donasi dalam implementasi:**
- Model `zis.donation` memiliki field `campaign_id` (Many2one ke `zis.campaign`)
- Field `donation_type` dengan pilihan ('zakat', 'infaq', 'shodaqoh')
- Field `amount` sebagai nominal donasi

### 1.3 Monitoring Dana Masuk

Untuk melihat perkembangan dana masuk:
1. **Menuju ke halaman kampanye**: `ZIS Management` > `Campaigns` > `ZIS Campaigns`
2. **Lihat kolom "Terkumpul"** untuk melihat jumlah donasi yang sudah masuk
3. **Gunakan fitur filter** untuk melihat donasi berdasarkan periode waktu atau jenis ZIS
4. **Analisis donasi**: `ZIS Management` > `Reports` > `ZIS Donations Report`

**Implementasi komputasi otomatis:**
- Method `_compute_collected` dalam model `zis.campaign` menghitung total donasi terkumpul
- Formula: `campaign.collected_amount = sum(donation.amount for donation in campaign.zis_donation_ids)`

---

## 2. Pengelolaan Dana ZIS

### 2.1 Klasifikasi Dana Berdasarkan Jenis ZIS

Pengelolaan dana ZIS dimulai dengan mengklasifikasikan dana sesuai dengan jenisnya:
- **Zakat**: Dana yang diwajibkan berdasarkan syariat Islam, harus disalurkan sesuai kategori mustahiq
- **Infaq**: Dana sukarela untuk kepentingan umat
- **Shodaqoh**: Dana pembersih harta atau sedekah

**Implementasi dalam modul ZIS:**
- Masing-masing model (`zis.campaign`, `zis.donation`, `zis.distribution`) memiliki field `zis_type` atau `donation_type`/`distribution_type`
- Field ini memiliki pilihan tetap: ('zakat', 'infaq', 'shodaqoh')
- Validasi dilakukan untuk memastikan penyaluran sesuai dengan jenis ZIS

### 2.2 Monitoring Rekening Dana ZIS

Untuk memantau kondisi keuangan ZIS:
1. **Menu**: `Accounting` > `Journal Entries` atau `Accounting` > `Dashboard`
2. **Filter berdasarkan jenis**: Gunakan filter untuk memisahkan transaksi Zakat, Infaq, dan Shodaqoh
3. **Laporan keuangan**: `Accounting` > `Reporting` > `Balance Sheet` dan `Profit & Loss`

### 2.3 Pemisahan Rekening

Penting untuk memisahkan rekening untuk:
- Dana Zakat
- Dana Infaq
- Dana Shodaqoh

Ini penting untuk memastikan dana disalurkan sesuai dengan tujuan dan peruntukannya.

### 2.4 Validasi dan Peninjauan Donasi

Setiap donasi yang masuk harus:
1. **Dicek validitasnya** melalui `ZIS Management` > `Donations`
2. **Verifikasi data donatur** untuk pelaporan
3. **Konfirmasi jenis ZIS** agar sesuai dengan klasifikasi
4. **Monitoring terkumpul** secara otomatis di halaman kampanye

**Contoh implementasi validasi:**
- Field `target_amount` dalam model `zis.campaign` wajib diisi
- Relasi antara `zis.donation` dan `zis.campaign` didefinisikan dengan `ondelete='cascade'`
- Field `amount` dalam `zis.donation` adalah wajib diisi dan merupakan nilai positif

---

## 3. Penyaluran Dana ZIS

### 3.1 Membuat Program Penyaluran

Sebelum menyalurkan dana, perlu membuat program penyaluran terlebih dahulu:

1. **Buka menu**: `ZIS Management` > `Distributions` > `ZIS Distributions`
2. **Klik "Create"** untuk membuat entri penyaluran baru
3. **Isi informasi penyaluran**:
   - **Nama Penyaluran**: Nama program penyaluran (contoh: "Bantuan Modal Usaha untuk Fakir Miskin")
   - **Jenis ZIS**: Pilih jenis ZIS yang disalurkan
   - **Nominal**: Jumlah dana yang disalurkan
   - **Penerima**: Nama penerima manfaat
   - **Tanggal Penyaluran**: Tanggal penyaluran dilakukan
   - **Kampanye Terkait**: Pilih kampanye ZIS sebagai sumber dana
   - **Kategori Mustahiq**: Sesuaikan dengan kategori penerima
   - **Catatan**: Informasi tambahan tentang penyaluran

**Model distribusi dalam implementasi:**
- Model `zis.distribution` memiliki field `distribution_type` dengan pilihan ('zakat', 'infaq', 'shodaqoh')
- Relasi Many2one ke `zis.campaign` melalui field `campaign_id`
- Relasi Many2one ke `zis.category` melalui field `category_id`

### 3.2 Verifikasi Kategori Mustahiq

Pastikan penyaluran dana sesuai dengan kategori mustahiq yang diizinkan dalam syariat Islam:
- **Fakir**: Orang yang tidak memiliki harta dan penghasilan
- **Miskin**: Orang yang memiliki penghasilan tapi tidak mencukupi kebutuhan pokok
- **Amil**: Pengelola zakat
- **Mualaf**: Orang yang baru masuk Islam
- **Riqab**: Budak yang ingin merdeka
- **Gharim**: Orang berhutang yang tidak mampu membayar
- **Fisabilillah**: Pejuang di jalan Allah
- **Ibnu Sabil**: Musafir yang kehabisan bekal

**Implementasi dalam modul ZIS:**
- Model `zis.category` digunakan untuk mengklasifikasikan mustahiq
- Field `category_id` dalam model `zis.distribution` untuk menghubungkan dengan kategori mustahiq
- Field `category_id` juga ada dalam model `zis.campaign` untuk menentukan target penerima

### 3.3 Penyaluran Melalui Kampanye

Jika dana disalurkan sebagai bagian dari kampanye ZIS:
1. **Pilih kampanye terkait** dalam form penyaluran
2. **Pastikan dana cukup** dalam kampanye tersebut
3. **Catat bukti penyaluran** (foto, dokumen, dll)
4. **Update status penyaluran** jika diperlukan

### 3.4 Pelaporan Penyaluran

Setelah penyaluran dilakukan:
1. **Laporan Penyaluran**: `ZIS Management` > `Reports` > `ZIS Distributions Report`
2. **Laporan Transparansi**: `ZIS Management` > `Reports` > `ZIS Financial Report`
3. **Update kampanye**: Jika kampanye sudah tuntas, ubah status menjadi "Ditutup"

**Struktur pelaporan dalam modul ZIS:**
- Data donasi ditautkan ke kampanye melalui relasi Many2one
- Data distribusi juga ditautkan ke kampanye dan kategori
- Field `notes` dalam `zis.distribution` untuk mencatat informasi tambahan

---

## 4. Laporan dan Transparansi

### 4.1 Laporan Keuangan ZIS

Untuk membuat laporan keuangan ZIS:
1. **Laporan Donasi**: `ZIS Management` > `Reports` > `ZIS Donations Report`
   - Total dana masuk
   - Rincian berdasarkan jenis ZIS
   - Rincian berdasarkan periode
2. **Laporan Penyaluran**: `ZIS Management` > `Reports` > `ZIS Distributions Report`
   - Total dana yang disalurkan
   - Rincian berdasarkan kategori mustahiq
   - Rincian berdasarkan program
3. **Laporan Rekapitulasi**: `ZIS Management` > `Reports` > `ZIS Financial Report`
   - Neraca ZIS (Dana Masuk - Dana Keluar)
   - Laporan Laba/Rugi (untuk dana produktif)

### 4.2 Transparansi untuk Donatur

Transparansi dapat disediakan melalui:
- **Website publik** yang menampilkan kampanye aktif dan progressnya
- **Dashboard internal** untuk memantau semua aktivitas ZIS
- **Laporan periodik** yang bisa diakses donatur
- **Notifikasi** tentang penyaluran dana

### 4.3 Audit dan Verifikasi

Pastikan sistem:
- Menyediakan jejak audit (audit trail) untuk semua transaksi
- Memiliki kontrol akses yang ketat
- Melakukan validasi data secara berkala
- Menyediakan laporan yang bisa diverifikasi

**Fitur audit dalam implementasi modul ZIS:**
- Semua model (`zis.campaign`, `zis.donation`, `zis.distribution`) secara otomatis menyimpan timestamp pembuatan dan perubahan
- Relasi antar model memungkinkan pelacakan alur dana dari kampanye ke donasi ke distribusi
- Model `zis.category` membantu dalam klasifikasi syariah

---

## 5. Tips dan Best Practice

### 5.1 Pengelolaan Kampanye Efektif
- Buat deskripsi kampanye yang jelas dan informatif
- Tetapkan target dana yang realistis
- Gunakan foto dan media visual untuk menarik perhatian
- Update kemajuan kampanye secara berkala

### 5.2 Pengelolaan Donasi
- Verifikasi identitas donatur jika nominal besar
- Simpan bukti donasi (transfer, cash, dll)
- Gunakan fitur kategorisasi dengan baik
- Pastikan donasi masuk ke rekening yang benar

### 5.3 Pengelolaan Penyaluran
- Pastikan penerima sesuai kategori mustahiq
- Dokumentasikan proses penyaluran
- Gunakan sistem verifikasi ganda
- Monitor dampak dari penyaluran

### 5.4 Keamanan dan Privasi
- Batasi akses hanya untuk pengelola terpercaya
- Backup data secara berkala
- Gunakan sistem otentikasi yang kuat
- Lindungi data pribadi donatur dan penerima

---

## 6. Kesimpulan

Modul ZIS pada Odoo menyediakan solusi komprehensif untuk mengelola operasional zakat, infak, dan shodaqoh secara profesional, transparan, dan efektif. Dengan mengikuti panduan ini, lembaga zakat dapat:

- Mengelola kampanye ZIS dengan efektif
- Menerima dan mengelola donasi dengan transparan
- Menyalurkan dana sesuai syariat Islam
- Membuat laporan yang akurat dan dapat dipercaya

Dengan pengelolaan yang baik, operasional ZIS dapat menjadi sarana untuk lebih dekat dengan masyarakat dan menyalurkan bantuan sesuai prinsip syariah.