# Modul Penghimpunan Zakat di Odoo

## Gambaran Umum

Modul penghimpunan zakat di Odoo dirancang untuk mencatat, mengelola, dan melaporkan proses pengumpulan zakat dari para muzakki (pembayar zakat). Modul ini bekerja sebagai bagian dari sistem ZIS (Zakat, Infak, Shodaqoh) yang lebih besar dan mendukung pelaporan serta akuntansi sesuai dengan prinsip PSAK 409.

## Tujuan Modul

1. Mencatat semua transaksi penghimpunan zakat secara akurat
2. Menyediakan sistem pelaporan yang komprehensif
3. Memastikan transparansi dan akuntabilitas pengelolaan dana zakat
4. Memfasilitasi integrasi dengan modul akuntansi dan laporan keuangan
5. Mendukung proses administrasi zakat yang efisien

## Struktur Data Utama

### 1. `zakat.type` - Jenis Zakat
Model ini mendefinisikan jenis-jenis zakat yang dapat dikumpulkan:

**Field Utama:**
- `name`: Nama jenis zakat (contoh: "Zakat Fitrah", "Zakat Mal", "Zakat Penghasilan")
- `description`: Deskripsi singkat tentang jenis zakat ini
- `amount_type`: Tipe jumlah zakat ("fixed" untuk jumlah tetap, "percentage" untuk persentase)
- `default_amount`: Jumlah standar zakat (jika berupa jumlah tetap)
- `percentage_rate`: Persentase zakat (jika berupa persentase, contoh: 2.5 untuk zakat penghasilan)
- `account_id`: Akun akuntansi yang digunakan untuk mencatat jenis zakat ini

### 2. `zakat.muzakki` - Data Muzakki
Model ini menyimpan informasi tentang pembayar zakat:

**Field Utama:**
- `name`: Nama lengkap muzakki
- `phone`: Nomor telepon kontak
- `email`: Alamat email
- `address`: Alamat lengkap
- `city`: Kota tempat tinggal
- `state_id`: Propinsi
- `zip`: Kode pos
- `notes`: Catatan tambahan
- `zakat_collection_ids`: Relasi ke transaksi penghimpunan zakat yang dilakukan

### 3. `zakat.collection` - Transaksi Penghimpunan Zakat
Model utama untuk mencatat setiap transaksi penghimpunan zakat:

**Field Utama:**
- `name`: Nomor referensi transaksi (otomatis)
- `collection_date`: Tanggal penghimpunan
- `zakat_type_id`: Jenis zakat yang dibayarkan
- `muzakki_id`: Muzakki yang membayar zakat
- `amount`: Jumlah zakat yang dibayarkan
- `payment_method`: Metode pembayaran ("cash", "transfer", "check", dll)
- `currency_id`: Mata uang yang digunakan
- `description`: Deskripsi tambahan
- `state`: Status transaksi ("draft", "confirmed", "paid", "cancelled")
- `partner_id`: Relasi ke contact/pelanggan di Odoo
- `analytic_account_id`: Akun analitik untuk pelacakan kegiatan
- `journal_id`: Jurnal akuntansi yang digunakan
- `move_id`: Relasi ke jurnal entri akuntansi (jika sudah diposting)

## Fitur Utama

### 1. Input Transaksi Penghimpunan
- Form transaksi yang mudah digunakan
- Validasi data sebelum menyimpan
- Auto-complete untuk data muzakki
- Kalkulasi jumlah zakat otomatis berdasarkan jenis zakat

### 2. Multiple Payment Methods
- Pembayaran tunai
- Transfer bank
- Cek
- Metode elektronik (jika diintegrasikan)
- Fitur untuk mencatat bukti pembayaran

### 3. Pengelolaan Data Muzakki
- Database muzakki yang lengkap
- Riwayat pembayaran zakat
- Kemampuan import/export data
- Sistem pencarian dan filter

### 4. Approval Workflow
- Proses konfirmasi transaksi
- Multi-level approval (jika diperlukan)
- Fitur untuk mencatat alasan penolakan

### 5. Integrasi Akuntansi
- Otomatisasi jurnal akuntansi
- Integrasi dengan chart of accounts
- Pengelompokan transaksi berdasarkan jenis zakat
- Konformitas dengan PSAK 409

### 6. Pelaporan
- Laporan penghimpunan harian/bulanan/tahunan
- Laporan per jenis zakat
- Laporan per wilayah/muzakki
- Grafik dan dashboard visual
- Export ke format Excel/PDF

### 7. Dashboard Monitoring
- Jumlah total zakat terkumpul
- Statistik penghimpunan
- Trend bulanan
- Progress terhadap target

## Integrasi dengan Sistem Lain

### 1. Modul Akuntansi
- Otomatisasi posting jurnal
- Pemetaan ke akun yang benar
- Pelaporan keuangan terpadu

### 2. Modul RKAT
- Integrasi dengan rencana anggaran tahunan
- Monitoring realisasi anggaran
- Pembuatan laporan kinerja

### 3. Modul Disbursement
- Koneksi ke modul penyaluran zakat
- Pelacakan dana dari penghimpunan ke penyaluran
- Transparansi alur dana

## UI/UX Elements

### Views
- **Form View**: Detail transaksi penghimpunan
- **Tree/List View**: Daftar transaksi penghimpunan
- **Search View**: Filter dan pencarian transaksi
- **Kanban View**: Tampilan kartu untuk manajemen muzakki
- **Dashboard View**: Monitoring real-time

### Security
- Hak akses berdasarkan peran
- Group akses: Administrator, Operator Penghimpunan, Auditor
- Pembatasan data berdasarkan wilayah/hak akses

## Contoh Alur Proses

### 1. Pencatatan Transaksi Baru
1. Operator membuka modul penghimpunan zakat
2. Klik "Create" untuk transaksi baru
3. Pilih jenis zakat dari dropdown
4. Cari/ketik nama muzakki (dengan auto-complete)
5. Masukkan jumlah zakat
6. Pilih metode pembayaran
7. Masukkan tanggal penghimpunan
8. Simpan dan konfirmasi transaksi

### 2. Proses Posting Akuntansi
1. Transaksi dalam status "confirmed" 
2. Sistem otomatis membuat jurnal akuntansi
3. Jurnal diposting ke buku besar
4. Dana zakat tercatat di akun amanah

### 3. Pelaporan
1. Akses laporan dari menu "Reporting"
2. Pilih periode dan kriteria filter
3. Generate laporan
4. Export atau cetak laporan

## Konfigurasi dan Setup

### 1. Persiapan Awal
- Setting jenis zakat
- Setting akun akuntansi
- Setting metode pembayaran
- Setting user dan hak akses

### 2. Data Master
- Import data muzakki (jika sudah ada)
- Setting default values
- Setting sequences untuk nomor transaksi

## Best Practices

1. **Konsistensi Nama Muzakki**: Gunakan sistem validasi untuk menghindari duplikasi nama
2. **Deskripsi Transaksi**: Isi deskripsi dengan informasi yang relevan
3. **Verifikasi Data**: Lakukan verifikasi sebelum konfirmasi transaksi
4. **Regular Backup**: Lakukan backup data secara teratur
5. **Monitoring Periodik**: Pantau secara berkala jumlah dan jenis zakat yang dikumpulkan

## Kepatuhan PSAK 409

Modul ini dirancang untuk mendukung kepatuhan terhadap PSAK 409 tentang Akuntansi untuk Lembaga Amil Zakat, Lembaga Pemberdayaan Umat, dan Baitul Maal. Beberapa aspek yang didukung:

1. Pencatatan dana zakat sebagai amanah (bukan aset organisasi)
2. Pemisahan antara dana operasional dan dana amil
3. Pelaporan terpisah untuk dana zakat dan operasional
4. Transparansi alur dana dari penghimpunan ke penyaluran