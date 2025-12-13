# Panduan Penggunaan Modul Akuntansi untuk Operasional ZIS (Zakat, Infak, Shodaqoh)
Berbasis pada Odoo 19 Community Edition dan Modul Base Accounting Kit

## Pendahuluan

Modul Base Accounting Kit menyediakan fitur komprehensif untuk manajemen akuntansi dalam Odoo 19 Community Edition, menambahkan kemampuan akuntansi yang lengkap pada sistem yang biasanya hanya tersedia di versi Enterprise. Panduan ini akan menjelaskan cara menggunakannya secara spesifik untuk operasional ZIS (Zakat, Infak, Shodaqoh) mulai dari penerimaan dana, pengelolaan dana, distribusi dana hingga pelaporan.

---

## 1. Setup Awal untuk Operasional ZIS

### 1.1 Konfigurasi Awal Modul Base Accounting Kit
1. **Pastikan modul terinstal**: Modul Base Accounting Kit harus diinstal dan aktif di sistem Anda
2. **Menu utama**: Setelah instalasi, menu utama akan berubah dari `Invoicing` menjadi `Accounting`

### 1.2 Konfigurasi Grup Akun
1. **Akses Menu**: `Accounting > Configuration > Account Groups`
2. **Buat Grup Akun ZIS**:
   - Grup Zakat: Kode `101`, Nama `Zakat`
   - Grup Infak: Kode `102`, Nama `Infak`
   - Grup Shodaqoh: Kode `103`, Nama `Shodaqoh`

### 1.3 Konfigurasi Akun
1. **Akses Menu**: `Accounting > Configuration > Chart of Accounts`
2. **Buat Akun untuk Jenis ZIS**:
   - Zakat: `101001 Zakat Keluar`, `101002 Zakat Masuk`
   - Infak: `102001 Infak Keluar`, `102002 Infak Masuk`
   - Shodaqoh: `103001 Shodaqoh Keluar`, `103002 Shodaqoh Masuk`
3. **Konfigurasi Akun Kas dan Bank**:
   - `Kas Tunai` (jenis: Cash): Akun untuk menyimpan dana tunai ZIS
   - `Kas Bank` atau nama rekening bank Anda (jenis: Bank): Akun untuk menyimpan dana di rekening bank ZIS
4. **Kaitkan Akun Kas dengan Jurnal**:
   - Akun Kas Tunai dikaitkan dengan jurnal `ZIS Cash`
   - Akun Kas Bank dikaitkan dengan jurnal `ZIS Bank`

### 1.4 Panduan Membuat Akun Baru
Saat membuat akun baru, penting untuk mengikuti struktur dan konvensi penamaan yang telah ditetapkan untuk memudahkan pelaporan dan konsistensi. Berikut adalah panduan untuk membuat akun baru yang sesuai dengan struktur ZIS:

**1. Struktur Kode Akun:**
   - Grup Zakat: Kode awalan `101`
   - Grup Infak: Kode awalan `102`
   - Grup Shodaqoh: Kode awalan `103`
   - Akun Pendapatan: Kode akhir `002` (misalnya `101002` untuk Zakat Masuk)
   - Akun Pengeluaran: Kode akhir `001` (misalnya `101001` untuk Zakat Keluar)
   - Akun Pendapatan Lain: Kode awalan `400` (misalnya `400001` untuk Pendapatan Donasi Non-Tunai)
   - Akun Beban/Aset: Kode awalan disesuaikan dengan jenis akun (500 untuk expense, 100-199 untuk asset)

**2. Contoh Pembuatan Akun Baru Berdasarkan Jenis:**
   - **Akun Pendapatan Donasi Tunai**:
     - Zakat Masuk Tunai: `101003 Zakat Masuk Tunai` (jenis: Other Income)
     - Infak Masuk Tunai: `102003 Infak Masuk Tunai` (jenis: Other Income)
     - Shodaqoh Masuk Tunai: `103003 Shodaqoh Masuk Tunai` (jenis: Other Income)

   - **Akun Pendapatan Lain-lain**:
     - Pendapatan Donasi Online: `401002 Pendapatan Donasi Online` (jenis: Other Income)
     - Pendapatan Investasi ZIS: `400002 Pendapatan Investasi ZIS` (jenis: Other Income)

   - **Akun Beban Operasional**:
     - Biaya Operasional Zakat: `101004 Biaya Operasional Zakat` (jenis: Expense)
     - Biaya Operasional Infak: `102004 Biaya Operasional Infak` (jenis: Expense)
     - Biaya Operasional Shodaqoh: `103004 Biaya Operasional Shodaqoh` (jenis: Expense)

   - **Akun Aset**:
     - Perlengkapan - Karpet: `110001 Perlengkapan - Karpet` (jenis: Current Assets)
     - Aset Tetap - Sound System: `120001 Aset Tetap - Sound System` (jenis: Fixed Assets)

**3. Langkah Membuat Akun Baru:**
   1. Akses menu: `Accounting > Configuration > Chart of Accounts`
   2. Klik tombol `Create` untuk membuat akun baru
   3. Isi informasi:
      - **Name**: Nama akun sesuai dengan panduan di atas
      - **Code**: Kode akun sesuai dengan struktur kode akun
      - **Account Type**: Pilih jenis akun yang sesuai (Income, Expense, Asset, etc.)
      - **Group**: Pilih grup akun terkait (Zakat, Infak, Shodaqoh) jika relevan
      - **Reconcile**: Centang jika akun ini akan digunakan untuk rekonsiliasi (biasanya untuk akun kas/bank/piutang/hutang)
   4. Simpan akun yang telah dibuat

**4. Catatan Penting:**
   - Pastikan kode akun unik dan tidak bentrok dengan akun yang sudah ada
   - Gunakan struktur grup akun untuk memudahkan pelaporan keuangan
   - Akun-akun dengan kode yang mengikuti struktur grup (101, 102, 103) akan otomatis terkelompok dalam laporan keuangan berdasarkan jenis ZIS

### 1.5 Konfigurasi Jurnal
1. **Akses Menu**: `Accounting > Configuration > Journals`
2. **Buat Jurnal untuk ZIS** berdasarkan rekomendasi (modul ini menambahkan fitur jurnal lengkap ke Community):

   **Rekomendasi Utama (3 Jurnal):**
   - `ZIS Bank` (jenis: Bank): Untuk transaksi yang masuk ke/dari rekening bank ZIS
   - `ZIS Cash` (jenis: Cash): Untuk transaksi tunai ZIS
   - `ZIS Receipts` (jenis: Miscellaneous): Untuk mencatat penerimaan dana ZIS secara umum

   **Catatan:** Jurnal `ZIS Bank` harus dikaitkan dengan rekening bank aktual yang digunakan oleh ZIS. Jurnal Miscellaneous digunakan untuk transaksi umum yang tidak secara langsung terkait dengan kas atau bank.

   **Alternatif Sederhana (2 Jurnal - untuk organisasi kecil):**
   - `ZIS Bank` (jenis: Bank): Untuk semua transaksi yang melibatkan rekening bank
   - `ZIS Cash` (jenis: Cash): Untuk semua transaksi tunai

---

## 2. Pengenalan Dasar Akuntansi untuk Pemula

### Apa itu Akuntansi dalam Konteks ZIS?
Akuntansi adalah sistem pencatatan keuangan yang membantu kita mencatat semua transaksi keuangan secara rapi dan sistematis. Dalam konteks ZIS ada beberapa konsep penting:

- **Debet**: Pencatatan uang keluar atau penerimaan barang
- **Kredit**: Pencatatan uang masuk atau pengeluaran barang
- **Akun Kas/Bank**: Tempat menyimpan dana ZIS
- **Akun Zakat Masuk/Keluar**: Memisahkan transaksi zakat dari infak/shodaqoh
- **Jurnal**: Buku besar tempat mencatat semua transaksi

### Jenis-jenis Akun yang Digunakan untuk ZIS
1. **Akun Harta (Asset)**: Uang di bank, kas, inventaris ZIS
2. **Akun Pendapatan (Income)**: Donasi zakat, infak, shodaqoh yang diterima
3. **Akun Pengeluaran (Expense)**: Aktivitas distribusi zakat, biaya operasional
4. **Akun Keuangan (Finance)**: Hutang/piutang jika ada transaksi syariah

### Pengertian Jurnal dalam Operasional ZIS
**Jurnal** adalah kategori buku besar yang digunakan untuk mengelompokkan jenis transaksi tertentu. Dalam operasional ZIS, jurnal digunakan untuk memisahkan transaksi penerimaan dan pengeluaran:

- **Jurnal Bank**: Digunakan untuk mencatat semua transaksi yang melibatkan rekening bank ZIS
- **Jurnal Kas**: Digunakan untuk mencatat semua transaksi tunai ZIS
- **Jurnal Penerimaan (Miscellaneous)**: Digunakan untuk mencatat semua penerimaan dana ZIS
- **Jurnal Pengeluaran (Miscellaneous)**: Digunakan untuk mencatat semua penyaluran dana ZIS

### Konfigurasi Rekening Bank - Dashboard Setup vs Multiple Bank Accounts
**1. Bank Setup di Dashboard (Fitur Awal):**
- Ini hanyalah fitur **helper** untuk membuat rekening bank pertama ZIS secara cepat
- Tidak terbatas hanya satu bank - ini hanya untuk kemudahan setup awal
- Membuat jurnal bank pertama secara otomatis

**2. Membuat Banyak Rekening Bank (Setelah Setup Awal):**
Untuk menambahkan bank tambahan setelah setup awal, Anda harus:
- Akses menu: `Accounting > Configuration > Journals > Create`
- Buat jurnal baru dengan jenis `Bank`
- Isi nama jurnal sesuai nama rekening bank (misalnya: "BCA", "Mandiri", "BNI")
- Hubungkan dengan akun bank yang sesuai di tab "Advanced Settings"
- Atur bank statement import jika ingin mengimpor mutasi bank

**3. Rekomendasi untuk Organisasi ZIS:**
- Gunakan fitur dashboard setup hanya untuk rekening utama
- Untuk rekening tambahan, buat jurnal bank secara manual di menu Journals
- Setiap rekening bank harus memiliki jurnal bank terpisah
- Selalu hubungkan jurnal bank dengan akun chart of accounts yang sesuai

---

## 3. Dana Masuk (Penerimaan ZIS)

### 3.1 Membuat Entri Jurnal untuk Donasi (Rekomendasi Utama)

**Jika donasi diterima langsung ke rekening bank ZIS:**
1. **Buka Menu**: `Accounting > Configuration > Journals > Action > Create Entry`
2. **Isi Informasi Entri Jurnal**:
   - Jurnal: Pilih `ZIS Bank`
   - Tanggal: Tanggal penerimaan donasi
   - Referensi: No referensi donasi atau nama donatur
3. **Tambahkan Baris Jurnal (Journal Items)**:
   - **Baris 1**: Akun Kas/Bank (Debet), Jumlah Donasi
   - **Baris 2**: Akun Zakat Masuk/Infak Masuk/Shodaqoh Masuk (Kredit), Jumlah Donasi
4. **Posting Entri Jurnal**

**Jika donasi dicatat secara umum tanpa menentukan metode pembayaran spesifik:**
1. **Buka Menu**: `Accounting > Configuration > Journals > Action > Create Entry`
2. **Isi Informasi Entri Jurnal**:
   - Jurnal: Pilih `ZIS Receipts`
   - Tanggal: Tanggal penerimaan donasi
   - Referensi: No referensi donasi atau nama donatur
3. **Tambahkan Baris Jurnal (Journal Items)**:
   - **Baris 1**: Akun Kas/Bank (Debet), Jumlah Donasi
   - **Baris 2**: Akun Zakat Masuk/Infak Masuk/Shodaqoh Masuk (Kredit), Jumlah Donasi
4. **Posting Entri Jurnal**

**Catatan Penting**: Pendekatan ini langsung mencatat bahwa dana sudah diterima secara tunai/transfer, tanpa melalui status piutang atau outstanding.

### 3.2 Membuat Faktur untuk Donasi (Alternatif untuk Dokumentasi Formal)
Pendekatan ini digunakan ketika Anda ingin membuat catatan formal yang awalnya berstatus "Account Receivable", kemudian dicatat sebagai pembayaran ketika dana benar-benar diterima.

**Langkah 1: Membuat Faktur**
1. **Buka Menu**: `Accounting > Customers > Customer Invoices > Create`
2. **Isi Informasi Faktur**:
   - Tipe: `Invoice`
   - Customer: Nama Donatur (bisa dibuat sebagai pelanggan)
   - Jurnal: `ZIS Receipts`
3. **Tambahkan Item Faktur**:
   - Deskripsi: `Donasi Zakat/Infak/Shodaqoh`
   - Akun: `Zakat Masuk` / `Infak Masuk` / `Shodaqoh Masuk`
   - Jumlah: Jumlah donasi
4. **Validasi Faktur**
   - Setelah divalidasi, status faktur akan menjadi "Account Receivable" atau "Outstanding Receipt"

**Langkah 2: Mencatat Pembayaran Donasi**
1. **Buka Menu**: `Accounting > Customers > Payments > Create`
2. **Isi Informasi Pembayaran**:
   - Partner: Pilih donatur yang sama dengan faktur
   - Payment Type: `Send Money` (jika uang diterima)
   - Amount: Jumlah pembayaran
   - Payment Method: Pilih metode pembayaran (Cash, Bank Transfer, dll)
3. **Pilih Invoice yang Dibayar**: Klik pada invoice yang ingin dibayar
4. **Lakukan Pembayaran**: Klik `Validate` untuk mencatat bahwa pembayaran telah diterima
   - Setelah pembayaran direkam, status faktur akan berubah dari "Outstanding Receipt" menjadi "Paid"

**Catatan Penting tentang Status Outstanding Receipt:**
- Ketika Anda menggunakan "Manual Payment" pada invoice, statusnya akan tetap "Outstanding Receipt" hingga Anda mencatat pembayarannya
- **Untuk mengkonfirmasi bahwa uang sudah benar-benar masuk**, Anda HARUS membuat entri pembayaran melalui `Accounting > Customers > Payments > Create`
- Hanya dengan mencatat pembayaran secara manual maka status invoice akan berubah menjadi "Paid" dan sistem akan mencatat bahwa dana telah diterima
- Jika status tetap "Outstanding Receipt", artinya sistem masih menganggap pembayaran belum diterima

### 3.3 Mencatat Donasi Barang (Non-Tunai)
Ketika ZIS menerima donasi dalam bentuk barang seperti karpet, sound system, mobil, atau peralatan lainnya, pencatatan tetap dilakukan dalam modul accounting.

**Langkah 1: Siapkan Akun-akun yang Dibutuhkan**
1. **Akses Menu**: `Accounting > Configuration > Chart of Accounts`
2. **Buat Akun Aset:**
   - `Perlengkapan - Karpet` (jenis: Current Assets) untuk barang yang akan digunakan ZIS
   - `Aset Tetap - Sound System` (jenis: Fixed Assets) untuk aset yang digunakan jangka panjang
   - `Pendapatan Donasi Non-Tunai` (jenis: Other Income) untuk mencatat nilai donasi barang

**Langkah 2: Buat Entri Jurnal**
1. **Buka Menu**: `Accounting > Configuration > Journals > Action > Create Entry`
2. **Isi Informasi Entri Jurnal**:
   - Jurnal: Pilih `ZIS Receipts`
   - Tanggal: Tanggal penerimaan donasi barang
   - Referensi: Deskripsi donasi barang dan nama donatur
3. **Tambahkan Baris Jurnal (Journal Items)**:
   - **Baris 1**: Akun Perlengkapan/Aset Tetap (Debet), Nilai Barang
   - **Baris 2**: Akun Pendapatan Donasi Non-Tunai (Kredit), Nilai Barang
4. **Posting Entri Jurnal**

**Contoh Kasus:**
ZIS menerima donasi karpet dari Pak Budi senilai Rp 1.500.000
- Jurnal: `ZIS Receipts`
- Perlengkapan - Karpet (Debet) Rp 1.500.000
- Pendapatan Donasi Non-Tunai (Kredit) Rp 1.500.000

**Catatan Penting:**
- Nilai barang didasarkan pada nilai wajar pasar saat tanggal penerimaan
- Perlukan dokumentasi pendukung seperti foto barang atau penilaian
- Jika barang langsung didistribusikan (bukan digunakan ZIS), gunakan akun khusus untuk persediaan distribusi

### 3.4 Pengelolaan Pernyataan Bank
1. **Akses Menu**: `Accounting > Configuration > Journals`
2. **Pilih jurnal bank** yang digunakan untuk menerima donasi (misalnya: `ZIS Bank`)
3. Di halaman jurnal bank, klik **tombol "Import Bank Statement"** atau gunakan fitur rekonsiliasi bank
4. **Upload File Pernyataan Bank** jika donasi diterima melalui transfer bank
5. **Gunakan Wizard Import Bank Statement**:
   - Format: CSV/OFX/QIF sesuai dengan bank Anda
   - Pilih jurnal bank terkait
6. **Rekonsiliasi Otomatis** untuk mencocokkan pembayaran donasi dengan entri faktur atau entri jurnal yang sudah dibuat

---

## 4. Pengelolaan Dana ZIS

### 4.1 Monitoring Dana Masuk dengan Buku Besar
1. **Buka Menu**: `Accounting > Reports > General Ledger`
2. **Filter berdasarkan**:
   - Akun: Pilih akun Zakat Masuk/Infak Masuk/Shodaqoh Masuk
   - Periode: Rentang waktu tertentu
3. **Analisis saldo dan transaksi** untuk setiap jenis ZIS

### 4.2 Monitoring Dana dengan Buku Harian
1. **Akses Menu**: `Accounting > Reporting > Day Book`
2. **Filter berdasarkan**:
   - Jurnal: `ZIS Receipts`
   - Tanggal: Periode waktu yang diinginkan
3. **Lihat transaksi harian** penerimaan dana ZIS

### 4.3 Buku Kas dan Buku Bank
Untuk monitoring arus kas dana ZIS:
1. **Buku Kas**: `Accounting > Reporting > Cash Book`
2. **Buku Bank**: `Accounting > Reporting > Bank Book`
3. **Filter sesuai kebutuhan** untuk melihat arus dana masuk

### 4.4 Pengelolaan Aset ZIS (Jika Relevan)
1. **Akses Menu**: `Accounting > Configuration > Assets`
2. **Buat Aset jika dana ZIS digunakan untuk investasi jangka panjang**:
   - Nama Aset: Deskripsikan aset yang dibeli dari dana ZIS
   - Kategori: Pilih kategori aset ZIS
   - Nilai: Biaya dari dana ZIS
3. **Gunakan Depresiasi Aset** jika relevan

---

## 5. Penyaluran Dana ZIS

### 5.1 Membuat Entri Jurnal untuk Distribusi
1. **Akses Menu**: `Accounting > Configuration > Journals > Action > Create Entry`
2. **Isi Informasi Entri Jurnal**:
   - Jurnal: `ZIS Disbursements`
   - Tanggal: Tanggal penyaluran
   - Referensi: Deskripsi program distribusi
3. **Tambahkan Baris Jurnal**:
   - **Baris 1**: Akun Zakat Keluar/Infak Keluar/Shodaqoh Keluar (Debet), Jumlah distribusi
   - **Baris 2**: Akun Kas/Bank (Kredit), Jumlah distribusi
4. **Posting Entri Jurnal**

### 5.2 Membuat Pembayaran Vendor
1. **Akses Menu**: `Accounting > Vendors > Vendor Bills > Create`
2. **Isi Informasi Tagihan**:
   - Supplier: Penerima manfaat atau rekanan program
   - Jurnal: `ZIS Disbursements`
3. **Tambahkan Item**:
   - Deskripsi: Program distribusi ZIS
   - Akun: `Zakat Keluar` / `Infak Keluar` / `Shodaqoh Keluar`
4. **Buat Pembayaran**:
   - `Accounting > Payments > Create`
   - Pilih tagihan yang sesuai
   - Metode Pembayaran: Transfer bank, cek, atau tunai

### 5.3 Tracking Distribusi dengan Kategori Mustahiq
1. **Buat Kategori Pelanggan** untuk mustahiq (penerima ZIS):
   - `Accounting > Contacts > Customers`
   - Tambahkan kategori seperti `Fakir`, `Miskin`, `Mualaf`, dll
2. **Gunakan Kategori ini dalam laporan** untuk memantau distribusi sesuai kriteria syariah

### 5.4 Penyaluran Melalui Lembaga Perantara (Workflow Approval)

Berbeda dengan charity biasa, penyaluran ZIS dapat dilakukan melalui lembaga perantara untuk meningkatkan efisiensi dan keahlian dalam distribusi. Proses ini membutuhkan workflow approval dan dokumentasi tambahan untuk menjaga akuntabilitas dan transparansi.

**A. Persiapan Dokumen**
- Proposal program dari lembaga perantara
- Anggaran dan rencana pelaksanaan
- Dokumentasi legalitas lembaga perantara
- Surat perjanjian kerjasama (MOU)
- Laporan pelaksanaan sebelumnya (jika pernah bekerjasama)

**B. Klasifikasi Lembaga Perantara**
- **Tier 1**: Lembaga besar dengan track record baik dan sertifikasi (approval: 2 level)
- **Tier 2**: Lembaga menengah dengan track record cukup baik (approval: 3 level)
- **Tier 3**: Lembaga baru/kecil atau lembaga pertama kali bekerjasama (approval: 4 level)

**C. Workflow Approval Berdasarkan Jumlah Dana dan Reputasi Lembaga**

**Approval Matrix berdasarkan Jumlah Dana:**
- **Transaksi < Rp 50.000.000**: Maksimal 2 approval (Penyelia ZIS + Manajemen Operasional)
- **Transaksi Rp 50.000.000 - Rp 200.000.000**: Minimal 3 approval (Penyelia ZIS + Manajemen + Komite Supervisi)
- **Transaksi > Rp 200.000.000**: Maksimal 4 approval (Penyelia + Manajemen + Komite Supervisi + Dewan Pengawas Syariah)

**Approval Matrix berdasarkan Klasifikasi Lembaga:**
- **Tier 1**: Minimal 2 approval (Penyelia ZIS + Manajemen Operasional)
- **Tier 2**: Minimal 3 approval (Penyelia ZIS + Manajemen + Komite Supervisi)
- **Tier 3**: Wajib 4 approval (Penyelia + Manajemen + Komite Supervisi + Dewan Pengawas Syariah)

**Langkah-langkah Workflow Approval:**
1. Pembuatan draft payment request di Odoo
2. Approval tahap 1: Penyelia ZIS (verifikasi kelengkapan dokumen)
3. Approval tahap 2: Manajemen operasional (verifikasi anggaran dan kebijakan)
4. Approval tahap 3: Komite supervisi (verifikasi kepatuhan dan efisiensi)
5. Approval tahap 4: Dewan pengawas syariah (verifikasi kepatuhan syariah)
6. Proses pembayaran setelah semua approval selesai

**D. Implementasi di Odoo:**

**1. Konfigurasi Jurnal Khusus:**
- Akses menu: `Accounting > Configuration > Journals > Create`
- Buat jurnal baru dengan nama: `ZIS Intermediary Disbursements`
- Jenis jurnal: `Purchase` atau `Miscellaneous` (tergantung preferensi)
- Kaitkan dengan akun kas/bank yang digunakan untuk pembayaran ke lembaga perantara
- Aktifkan fitur "Allow Cancel on Posted Entries" jika diperlukan untuk revisi

**2. Konfigurasi Purchase Order Workflow:**
- Akses menu: `Purchase > Configuration > Settings`
- Aktifkan "Purchase Approval Workflow"
- Konfigurasi approval limits berdasarkan jumlah transaksi
- Gunakan fitur "Approve Automatically When Amount is Lower Than" untuk transaksi kecil
- Atur approval matrix di `Purchase > Configuration > Approval Rules`

**3. Approval Matrix Berdasarkan Nilai Transaksi:**
- Akses menu: `Purchase > Configuration > Approval Rules`
- Buat aturan approval berdasarkan rentang nilai:
  - < Rp 50.000.000: Hanya persetujuan manajer
  - Rp 50.000.000 - Rp 200.000.000: Persetujuan manajer + direktur
  - > Rp 200.000.000: Persetujuan manajer + direktur + dewan pengawas

**4. Dokumentasi dalam Sistem:**
- Gunakan fitur attachment Odoo untuk mengupload kontrak kerjasama
- Gunakan field description untuk mencantumkan nomor MOU dan tanggal
- Tambahkan custom fields jika diperlukan untuk melacak status pelaporan dari lembaga perantara

**5. Custom Module (Opsional):**
- Jika organisasi memiliki kemampuan IT, dapat dikembangkan custom module untuk approval workflow yang lebih kompleks
- Module dapat mencakup fitur penilaian lembaga perantara (scoring system)
- Integrasi dengan sistem dokumentasi eksternal jika diperlukan

**E. Dokumentasi Tambahan**

**1. Dokumen Prasyarat Kerjasama:**
- Surat perjanjian kerjasama (MOU) yang ditandatangani kedua belah pihak
- Dokumen legalitas lembaga perantara (izin operasional, NPWP, SK Pengurus, dll)
- Proposal program distribusi dari lembaga perantara
- Rencana anggaran biaya (RAB) untuk program yang akan dilaksanakan
- Laporan pelaksanaan program sebelumnya (jika pernah bekerjasama)

**2. Dokumen Transaksi:**
- Purchase order sebagai dasar pembayaran
- Bukti transfer dana ke lembaga perantara
- Kontrak pelaksanaan program distribusi
- Laporan penggunaan dana dari lembaga perantara
- Laporan pelaksanaan program distribusi (termasuk daftar mustahik dan jumlah bantuan)

**3. Dokumentasi dalam Sistem Odoo:**
- Gunakan fitur attachment untuk mengupload semua dokumen pendukung ke dalam purchase order
- Gunakan field notes/description untuk mencantumkan nomor MOU, tanggal, dan periode berlaku
- Gunakan custom fields (jika tersedia) untuk melacak tanggal laporan pertanggungjawaban
- Gunakan tags untuk mengkategorisasi jenis program atau wilayah distribusi

**4. Sistem Pelacakan dan Audit:**
- Sistem pelacakan distribusi (tracking report) per lembaga perantara
- Audit internal antar-lembaga melalui sampling atau kunjungan lapangan
- Sistem rating/peringkat untuk lembaga perantara berdasarkan kinerja
- Jadwal pelaporan periodik (bulanan, triwulanan, tahunan) dari lembaga perantara

**5. Best Practices Verifikasi Lembaga Perantara:**
- Lakukan due diligence menyeluruh sebelum menjalin kerjasama pertama
- Evaluasi kinerja lembaga perantara secara periodik (minimal tahunan)
- Buat checklist standar verifikasi: legalitas, transparansi laporan, cakupan distribusi
- Kembangkan sistem rating berbasis kinerja dan kepatuhan syariah
- Lakukan kunjungan lapangan secara berkala untuk memverifikasi distribusi langsung ke mustahik
- Bangun kerjasama jangka panjang dengan lembaga yang terbukti kredibel dan efektif
- Terapkan prinsip "trust but verify" - berikan kepercayaan namun tetap lakukan pengawasan
- Buat standar operasional prosedur (SOP) kerjasama yang disepakati bersama lembaga perantara

### 5.5 Contoh Kasus: Penyaluran Zakat Melalui Lembaga Perantara

**Studi Kasus: Penyaluran Zakat Produktif Melalui Lembaga "Bina Ummat Mandiri"**

Lembaga ZIS "Rahmatan Lil Alamin" ingin menyalurkan dana zakat sebesar Rp 150.000.000 melalui lembaga perantara "Bina Ummat Mandiri" untuk program zakat produktif berupa bantuan usaha mikro bagi mustahik.

**Langkah-Langkah Implementasi:**

**1. Persiapan Dokumen:**
- Cek klasifikasi lembaga: "Bina Ummat Mandiri" termasuk Tier 2 (sudah pernah bekerjasama sebelumnya dengan hasil baik)
- Periksa legalitas: Surat keterangan operasional, NPWP, struktur kepengurusan
- Verifikasi proposal: Rencana program zakat produktif, target mustahik, dan mekanisme pendampingan

**2. Proses Approval:**
- Nilai transaksi: Rp 150.000.000 (masuk kategori Rp 50M - Rp 200M)
- Klasifikasi lembaga: Tier 2
- Kebutuhan approval: 3 level (Penyelia ZIS + Manajemen + Komite Supervisi)

**3. Implementasi di Odoo:**
- Buat Purchase Order dengan supplier "Bina Ummat Mandiri"
- Gunakan jurnal "ZIS Intermediary Disbursements"
- Upload dokumen MOU dan proposal program sebagai attachment
- Atur approval sequence sesuai matrix

**4. Eksekusi Pembayaran:**
- Setelah semua approval selesai, lakukan pembayaran melalui jurnal yang telah ditentukan
- Simpan bukti transfer sebagai dokumentasi
- Catat nomor MOU dan tanggal pelaksanaan di deskripsi transaksi

**5. Monitoring dan Evaluasi:**
- Tetapkan jadwal pelaporan dari lembaga perantara (misal: 3 bulan sekali)
- Lakukan sampling lapangan untuk verifikasi distribusi
- Evaluasi kinerja lembaga untuk kerjasama berikutnya

Dengan pendekatan ini, lembaga ZIS dapat memastikan bahwa dana zakat disalurkan secara efektif dan akuntabel melalui lembaga perantara yang terpercaya.

---

## 6. Laporan dan Transparansi

### 6.1 Laporan Laba Rugi ZIS (Profit & Loss)
1. **Akses Menu**: `Accounting > Reports > Financial Reports > Profit and Loss`
2. **Filter berdasarkan**:
   - Tanggal: Periode laporan
   - Tampilkan Perbandingan (opsional)
3. **Gunakan untuk melihat arus dana** Zakat, Infak, dan Shodaqoh

### 6.2 Neraca Saldo ZIS
1. **Akses Menu**: `Accounting > Reports > Trial Balance`
2. **Filter berdasarkan tanggal** periode yang diinginkan
3. **Analisis saldo akun ZIS** untuk melihat jumlah dana yang tersisa

### 6.3 Laporan Arus Kas ZIS
1. **Akses Menu**: `Accounting > Reports > Cash Flow Statement`
2. **Filter berdasarkan periode** tertentu
3. **Lihat arus masuk dan keluar dana ZIS** dalam bentuk laporan arus kas

### 6.4 Laporan Umur Piutang
Jika ZIS memiliki komponen pinjaman berbasis syariah:
1. **Akses Menu**: `Accounting > Reports > Ageing Report`
2. **Filter untuk akun piutang terkait ZIS**
3. **Monitor usia pelunasan pinjaman syariah**

### 6.5 Laporan Jurnal Umum
1. **Akses Menu**: `Accounting > Configuration > Journals > Action > Print > General Journal`
2. **Pilih periode laporan**
3. **Review seluruh entri jurnal ZIS** untuk audit dan transparansi

---

## 7. Fitur Tambahan untuk ZIS

### 7.1 Pengaturan Kredit Limit (Jika Relevan)
1. **Akses Menu**: `Accounting > Customers > Credit Limits`
2. **Atur batas kredit** untuk rekanan ZIS jika diperlukan

### 7.2 Pengingat Penagihan (Follow-up)
1. **Akses Menu**: `Accounting > Customers > Follow-ups`
2. **Gunakan untuk mengingatkan penyaluran** yang belum diselesaikan

### 7.3 Penguncian Tanggal Akuntansi
1. **Akses Menu**: `Accounting > Configuration > Lock Dates`
2. **Gunakan untuk mengunci periode akuntansi** tertentu setelah laporan disetujui

### 7.4 Laporan Pajak (Jika Relevan)
1. **Akses Menu**: `Accounting > Reporting > Tax Reports`
2. **Khusus jika ZIS memiliki kewajiban pajak** terkait pengelolaan dana

---

## 8. Praktik Terbaik Penggunaan Modul Akuntansi untuk ZIS

### 8.1 Klasifikasi Akun
- Pisahkan akun untuk Zakat, Infak, dan Shodaqoh secara jelas
- Gunakan kode akun yang konsisten dan mudah dipahami
- Gunakan kategori akun untuk memudahkan pelaporan

### 8.2 Pemilihan Jurnal
- Gunakan 3 jurnal utama sebagai rekomendasi: `ZIS Bank`, `ZIS Cash`, dan `ZIS Receipts`
- Untuk organisasi kecil, boleh mulai dengan 2 jurnal: `ZIS Bank` dan `ZIS Cash`
- Pilih jurnal berdasarkan jenis transaksi: tunai → `ZIS Cash`, bank → `ZIS Bank`, penerimaan umum → `ZIS Receipts`
- Ingat: 1 transaksi hanya dicatat di 1 jurnal saja

### 8.2.1 Transaksi Antar Jurnal
- Sering terjadi saat dana cash dipindahkan ke rekening bank
- Gunakan jurnal Miscellaneous atau tetap di jurnal asal untuk mencatat perpindahan dana internal
- Contoh: saat menyetorkan uang cash ke rekening bank ZIS

### 8.2.2 Konfigurasi Akun Kas dan Bank
- Pastikan akun `Kas Tunai` (jenis: Cash) dan `Kas Bank` (jenis: Bank) telah dibuat terlebih dahulu sebelum melakukan transaksi
- Akun ini akan digunakan sebagai baris jurnal ketika mencatat penerimaan dan pengeluaran dana
- Akun Kas Tunai digunakan untuk transaksi tunai, Akun Kas Bank digunakan untuk transaksi rekening bank

### 8.3 Transparansi dan Audit Trail
- Gunakan referensi yang jelas untuk setiap transaksi
- Simpan dokumen pendukung untuk setiap entri jurnal
- Gunakan fitur lock date untuk menjaga integritas data

### 8.4 Pelaporan Periodik
- Buat jadwal pelaporan bulanan/tahunan untuk ZIS
- Gunakan wizard reporting untuk membuat laporan konsisten
- Ekspor laporan dalam format yang mudah dibagikan

### 8.5 Pencatatan Donasi Barang (Non-Tunai)
- Untuk donasi barang seperti karpet, sound system, atau mobil, cukup gunakan modul accounting saja
- Tidak perlu modul inventory untuk mencatat donasi barang kecuali jika ZIS memiliki sistem inventory yang kompleks
- Gunakan akun aset (Current Assets atau Fixed Assets) untuk mencatat nilai barang
- Gunakan akun pendapatan khusus untuk donasi non-tunai

### 8.6 Validasi dan Verifikasi
- Gunakan fitur reconcilation untuk verifikasi pembayaran
- Lakukan rekonsiliasi bank secara rutin
- Pastikan entri akuntansi sesuai dengan dokumen pendukung

---

## 9. Contoh Kasus Implementasi

### 9.1 Menerima Donasi Zakat Online
1. Donatur mentransfer dana zakat ke rekening ZIS
2. Download pernyataan bank dalam format CSV
3. Akses menu: `Accounting > Configuration > Journals`
4. Pilih jurnal bank yang digunakan untuk menerima donasi (misalnya: `ZIS Bank`)
5. Di halaman jurnal bank, klik tombol **"Import Bank Statement"**
6. Upload file pernyataan bank ke wizard import
7. Gunakan wizard import untuk memproses pernyataan bank
8. Rekonsiliasi otomatis akan mencocokkan pembayaran donasi dengan entri faktur atau entri jurnal yang sesuai

### 9.2 Mendistribusikan Zakat ke Mustahiq
1. Buat entri jurnal dengan jurnal `ZIS Disbursements`
2. Debet `Akun Zakat Keluar`, Kredit `Akun Kas`
3. Tambahkan informasi penerima manfaat di deskripsi
4. Posting entri dan simpan bukti pembayaran

### 9.3 Membuat Laporan Transparansi
1. Gunakan `Financial Report` untuk membuat laporan laba rugi ZIS
2. Filter untuk periode yang relevan
3. Ekspor dalam format PDF untuk transparansi kepada donatur
4. Tambahkan narasi dan informasi kontekstual

### 9.4 Mencatat Donasi Barang (Contoh: Karpet)
1. Pastikan akun `Perlengkapan - Karpet` (jenis: Current Assets) dan `Pendapatan Donasi Non-Tunai` (jenis: Other Income) telah dibuat di `Accounting > Configuration > Chart of Accounts`
2. ZIS menerima donasi karpet dari Pak Budi senilai Rp 1.500.000
3. Catat transaksi di `Accounting > Configuration > Journals > Action > Create Entry`
4. Pilih jurnal: `ZIS Receipts`
5. Tambahkan baris jurnal:
   - Perlengkapan - Karpet (Debet) Rp 1.500.000
   - Pendapatan Donasi Non-Tunai (Kredit) Rp 1.500.000
6. Lampirkan dokumentasi pendukung (foto karpet, penilaian, dsb)
7. Posting entri jurnal

### 9.5 Transfer Dana Antar Kas (Cash ke Bank)
1. Pastikan akun `Kas Tunai` dan `Kas Bank` telah dibuat di `Accounting > Configuration > Chart of Accounts`
2. ZIS menerima infak cash dari masyarakat sejumlah Rp 3.000.000
3. Catat transaksi di `Accounting > Configuration > Journals > Action > Create Entry`
4. Pilih jurnal: `ZIS Cash`
5. Tambahkan baris jurnal:
   - Kas Tunai (Debet) Rp 3.000.000
   - Pendapatan Infak Masuk (Kredit) Rp 3.000.000
6. Beberapa hari kemudian, setor dana cash ke rekening bank ZIS sejumlah Rp 2.500.000
7. Buat entri jurnal baru di `ZIS Cash` atau Miscellaneous:
   - Kas Bank (Debet) Rp 2.500.000
   - Kas Tunai (Kredit) Rp 2.500.000
8. Posting kedua entri jurnal tersebut

---

## 10. Implementasi PSAK 409 pada Sistem ZIS

### 10.1 Pengenalan PSAK 409

**PSAK 409** berjudul *Zakat pada Lembaga Amil Zakat dan Badan Usaha* adalah standar akuntansi yang dikeluarkan oleh Ikatan Akuntan Indonesia (IAI) untuk mengatur pelaporan keuangan lembaga zakat dan badan usaha terkait zakat. PSAK ini menggantikan praktik akuntansi sebelumnya dan memberikan panduan spesifik untuk:

- Pengakuan dan penilaian zakat, infak, dan shodaqoh
- Penyajian dan pengungkapan informasi keuangan zakat
- Pelaporan yang sesuai dengan prinsip syariah
- Pemisahan dana amanah dari dana operasional lembaga

**Tujuan PSAK 409:**
1. Menyediakan standarisasi pelaporan keuangan untuk lembaga zakat
2. Menjamin transparansi dan akuntabilitas dalam pengelolaan dana zakat
3. Menciptakan konsistensi dalam pengakuan, pengukuran, dan penyajian pos-pos zakat
4. Mendukung kepercayaan publik terhadap lembaga zakat

### 10.2 Konsep Dasar dalam PSAK 409

**1. Amanah (Trust)**
- Zakat, infak, dan shodaqoh yang diterima oleh lembaga amil adalah **amanah** yang harus dikelola dan didistribusikan sesuai syariah
- Dalam akuntansi, ini dianggap sebagai **aset** yang dimiliki oleh mustahik/donatur, bukan lembaga amil
- Harus dicatat secara terpisah dari aset operasional lembaga

**2. Kewajiban Distribusi**
- Lembaga amil bertanggung jawab untuk mendistribusikan dana kepada mustahik
- Dana yang diterima tetapi belum didistribusikan dicatat sebagai **kewajiban** (liability)
- Kewajiban ini harus dipenuhi dalam periode yang wajar sesuai kebijakan distribusi

**3. Pendapatan Amil**
- Bagian dari dana zakat yang menjadi hak lembaga amil (biasanya 2.5% atau 12.5%)
- Ini adalah **pendapatan operasional** lembaga amil, bukan dana amanah
- Harus dicatat secara terpisah dari dana amanah

**4. Beban Operasional Amil**
- Biaya-biaya yang dikeluarkan untuk mengelola dana zakat
- Termasuk biaya administrasi, operasional, dan distribusi
- Harus dicatat dan dilaporkan secara transparan

### 10.3 Implementasi dalam Sistem Akuntansi Odoo

**A. Struktur Akun Menurut PSAK 409:**

```
ASET (Amanah - bukan milik lembaga):
├── 110xxx - Amanah Zakat (Aset Lancar)
├── 120xxx - Amanah Infak (Aset Lancar)
├── 130xxx - Amanah Shodaqoh (Aset Lancar)
├── 110002 - Kas Amanah Zakat (Aset Lancar - Kas)
├── 110003 - Rekening Amanah Zakat (Aset Lancar - Bank)

KEWAJIBAN (Dana untuk Didistribusikan):
├── 210001 - Zakat yang Harus Didistribusikan (Kewajiban Lancar)
├── 220001 - Infak yang Harus Didistribusikan (Kewajiban Lancar)
├── 230001 - Shodaqoh yang Harus Didistribusikan (Kewajiban Lancar)

ASET (Operasional Lembaga):
├── 100001 - Kas Operasional Amil (Aset Lancar - Kas)
├── 100002 - Rekening Operasional Amil (Aset Lancar - Bank)

PENDAPATAN (Operasional Lembaga):
├── 400001 - Pendapatan Amil Zakat
├── 400002 - Pendapatan Amil Infak
├── 400003 - Pendapatan Amil Shodaqoh

BEBAN (Operasional Lembaga):
├── 500001 - Beban Distribusi Zakat
├── 500002 - Beban Distribusi Infak
├── 500003 - Beban Distribusi Shodaqoh
├── 500004 - Beban Operasional Amil
```

**B. Jurnal Transaksi Menurut PSAK 409:**

**1. Penerimaan Zakat Tunai:**
```
Dr. Kas Amanah Zakat (110002)           Rp X,XXX,XXX
    Cr. Zakat yang Harus Didistribusikan (210001)    Rp X,XXX,XXX
```
*Catatan: Mencerminkan bahwa uang masuk adalah amanah yang harus didistribusikan*

**2. Penerimaan Zakat Non-Tunai:**
```
Dr. Aset Non-Tunai Amanah (110004)      Rp X,XXX,XXX
    Cr. Zakat yang Harus Didistribusikan (210001)    Rp X,XXX,XXX
```

**3. Distribusi Zakat ke Mustahik:**
```
Dr. Beban Distribusi Zakat (500001)     Rp X,XXX,XXX
    Cr. Kas Amanah Zakat (110002)           Rp X,XXX,XXX
    Cr. Zakat yang Harus Didistribusikan (210001)    Rp X,XXX,XXX  [negatif untuk mengurangi kewajiban]
```

**4. Pengakuan Pendapatan Amil (2.5%):**
```
Dr. Zakat yang Harus Didistribusikan (210001)    Rp X,XXX,XXX
    Cr. Pendapatan Amil Zakat (400001)         Rp X,XXX,XXX
```

**5. Beban Operasional Amil:**
```
Dr. Beban Operasional Amil (500004)     Rp X,XXX,XXX
    Cr. Kas Operasional Amil (100001)           Rp X,XXX,XXX
```

### 10.4 Jurnal Transaksi Spesifik dalam Odoo

Jika menggunakan modul Base Accounting Kit yang telah dimodifikasi untuk PSAK 409, berikut adalah langkah-langkah pencatatan:

**A. Mencatat Penerimaan Amanah (Zakat):**
1. Akses Menu: `Accounting > Configuration > Journals > Action > Create Entry`
2. Pilih Jurnal: `Penerimaan Amanah` (RPA) atau `Kas Amanah Zakat` (AAC)
3. Isi Entri Jurnal:
   - Debet: `Kas Amanah Zakat` (110002) atau `Rekening Amanah Zakat` (110003)
   - Kredit: `Zakat yang Harus Didistribusikan` (210001)

**B. Mencatat Penyaluran Zakat:**
1. Akses Menu: `Accounting > Configuration > Journals > Action > Create Entry`
2. Pilih Jurnal: `Penyaluran Amanah` (PSA)
3. Isi Entri Jurnal:
   - Debet: `Beban Distribusi Zakat` (500001)
   - Kredit: `Kas Amanah Zakat` (110002)
   - Kredit: `Zakat yang Harus Didistribusikan` (210001) [negatif untuk mengurangi liability]

**C. Mencatat Pendapatan Amil:**
1. Akses Menu: `Accounting > Configuration > Journals > Action > Create Entry`
2. Pilih Jurnal: `Pendapatan Amil` (PAM)
3. Isi Entri Jurnal:
   - Debet: `Zakat yang Harus Didistribusikan` (210001)
   - Kredit: `Pendapatan Amil Zakat` (400001)

### 10.5 Konfigurasi Modul dalam Odoo untuk PSAK 409

Saat menggunakan modul ZIS dengan modifikasi PSAK 409, Anda akan menemukan:

**A. Grup Akun Terpisah:**
- `Amanah Zakat` (kode awalan 110): Untuk mengelompokkan akun amanah zakat
- `Amanah Infak` (kode awalan 120): Untuk mengelompokkan akun amanah infak
- `Amanah Shodaqoh` (kode awalan 130): Untuk mengelompokkan akun amanah shodaqoh
- `Distribusi Zakat` (kode awalan 210): Untuk mengelompokkan liability distribusi
- `Pendapatan Amil`: Untuk mengelompokkan pendapatan operasional
- `Beban Operasional Amil`: Untuk mengelompokkan beban operasional

**B. Jurnal Terpisah:**
- `Bank Amanah Zakat` (AAB): Untuk transaksi bank yang berkaitan dengan dana amanah
- `Kas Amanah Zakat` (AAC): Untuk transaksi tunai yang berkaitan dengan dana amanah
- `Bank Operasional Amil` (OAB): Untuk transaksi bank operasional lembaga
- `Kas Operasional Amil` (OAC): Untuk transaksi tunai operasional lembaga
- `Penerimaan Amanah` (RPA): Untuk mencatat semua penerimaan amanah
- `Penyaluran Amanah` (PSA): Untuk mencatat semua distribusi amanah
- `Pendapatan Amil` (PAM): Untuk mencatat pendapatan operasional amil

### 10.6 Pelaporan Menurut PSAK 409

**A. Laporan Posisi Keuangan (Neraca):**
Dalam laporan posisi keuangan, dana amanah harus dipisahkan dari aset lembaga:
- Aset: Kas/Bank Zakat muncul sebagai **Amanah Zakat** bukan aset lembaga
- Kewajiban: Zakat yang harus didistribusikan sebagai **liability terpisah**
- Ekuitas: Hanya mencakup aset dan ekuitas operasional lembaga, bukan dana amanah

**B. Laporan Aktivitas Amanah:**
```
PENDAPATAN ZAKAT:
- Zakat Fitrah                    Rp XXX,XXX,XXX
- Zakat Mal                       Rp XXX,XXX,XXX
- Pendapatan Zakat (untuk Amil)   Rp XXX,XXX,XXX

BEBAN ZAKAT:
- Beban Distribusi Zakat          Rp XXX,XXX,XXX
- Beban Operasional Amil          Rp XXX,XXX,XXX

SALDO DANA ZAKAT:
- Zakat Diterima                  Rp XXX,XXX,XXX
- Zakat Didistribusikan           Rp XXX,XXX,XXX
- Zakat Belum Didistribusikan     Rp XXX,XXX,XXX
```

**C. Laporan Arus Kas Amanah:**
- Harus memisahkan arus kas operasional lembaga dari arus kas dana amanah
- Menunjukkan dengan jelas sumber dan penggunaan dana amanah

**D. Pengungkapan:**
- Harus mengungkapkan kebijakan akuntansi yang mengikuti PSAK 409
- Menyatakan bahwa dana amanah bukan merupakan aset lembaga
- Menjelaskan kebijakan distribusi dan penggunaan dana amil

### 10.7 Praktik Terbaik Implementasi PSAK 409 dalam Odoo

**1. Pemisahan yang Jelas:**
- Selalu pisahkan dana amanah dari dana operasional lembaga
- Gunakan kode akun yang konsisten dan mudah diidentifikasi
- Gunakan jurnal yang berbeda untuk aktivitas amanah dan operasional

**2. Dokumentasi yang Lengkap:**
- Simpan semua bukti transaksi untuk setiap aktivitas amanah
- Gunakan referensi transaksi yang jelas dan deskriptif
- Lakukan rekonsiliasi bank secara rutin untuk dana amanah

**3. Pelaporan yang Transparan:**
- Buat laporan keuangan terpisah untuk aktivitas amanah dan operasional
- Gunakan sistem pelaporan yang mudah dipahami oleh stakeholder
- Publikasikan laporan secara periodik untuk transparansi

**4. Pengendalian Internal:**
- Terapkan approval workflow untuk semua transaksi amanah
- Pisahkan fungsi penerimaan, pengelolaan, dan distribusi dana
- Lakukan audit internal secara berkala

**5. Pengawasan Syariah:**
- Terlibatkan Dewan Pengawas Syariah dalam pengelolaan dana amanah
- Pastikan distribusi sesuai dengan kriteria mustahik yang ditentukan
- Dokumentasikan kepatuhan terhadap prinsip syariah

### 10.8 Akuntansi untuk Penyaluran Melalui Lembaga Perantara

Dalam praktiknya, ZIS sering disalurkan melalui lembaga perantara untuk meningkatkan efisiensi distribusi. Dari perspektif PSAK 409, penyaluran melalui lembaga perantara tetap merupakan distribusi amanah yang harus dicatat sebagai pengurangan kewajiban distribusi.

**A. Perlakuan Akuntansi:**
- Penyaluran dana ke lembaga perantara tetap diklasifikasikan sebagai **pengeluaran amanah**, bukan pengeluaran operasional
- Akun yang digunakan: `Beban Distribusi Zakat/Infak/Shodaqoh` (500001-500003)
- Kewajiban distribusi tetap berkurang saat dana disalurkan ke lembaga perantara
- Dana yang disalurkan tetap merupakan amanah dan tidak berpindah kepemilikan

**B. Jurnal Transaksi untuk Penyaluran Melalui Perantara:**
```
Dr. Beban Distribusi Zakat (500001)     Rp X,XXX,XXX
    Cr. Kas Amanah Zakat (110002)           Rp X,XXX,XXX
    Cr. Zakat yang Harus Didistribusikan (210001)    Rp X,XXX,XXX  [negatif untuk mengurangi kewajiban]
```

**Catatan:** Penggunaan dana oleh lembaga perantara menjadi tanggung jawab lembaga perantara tersebut terhadap mustahik, tetapi dari sisi lembaga ZIS, kewajiban distribusi telah dipenuhi.

**C. Dokumentasi Khusus:**
- Kontrak kerjasama yang menyatakan bahwa lembaga perantara menjadi perpanjangan tangan lembaga ZIS
- Laporan pertanggungjawaban dari lembaga perantara sebagai bukti penyaluran sesungguhnya kepada mustahik
- Sertifikat penyaluran dari lembaga perantara yang menyatakan bahwa dana telah disalurkan sesuai prinsip syariah

**D. Pengungkapan dalam Laporan Keuangan:**
- Laporan keuangan harus mengungkapkan jumlah dana yang disalurkan melalui lembaga perantara
- Harus menjelaskan kriteria pemilihan lembaga perantara
- Harus menyatakan bahwa meskipun melalui perantara, distribusi tetap dianggap sebagai pemenuhan kewajiban amanah

Dengan implementasi PSAK 409 dalam sistem Odoo, lembaga ZIS dapat memastikan bahwa pengelolaan dana amanah dilakukan secara profesional, transparan, dan sesuai dengan standar akuntansi Indonesia serta prinsip syariah.

## 11. Kesimpulan

Modul Base Accounting Kit dalam Odoo 19 menyediakan kerangka kerja komprehensif untuk mengelola operasional ZIS secara profesional dan transparan. Dengan mengikuti panduan ini, lembaga ZIS dapat:

- Mengelola penerimaan dana dengan sistem akuntansi yang robust
- Memantau dan mengklasifikasikan dana berdasarkan jenis ZIS
- Menyalurkan dana dengan dokumentasi dan kontrol yang baik
- Membuat laporan keuangan yang akurat dan dapat dipercaya
- Menyediakan transparansi kepada para donatur dan stakeholder
- Memenuhi standar akuntansi PSAK 409 untuk lembaga zakat

Dengan penggunaan modul akuntansi yang tepat dan implementasi PSAK 409 yang benar, operasional ZIS dapat menjadi lebih efisien, akuntabel, dan sesuai dengan prinsip syariah serta standar akuntansi Indonesia.