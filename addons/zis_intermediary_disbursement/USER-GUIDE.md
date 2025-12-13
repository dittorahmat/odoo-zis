# Panduan Pengguna Modul ZIS Intermediary Disbursement

## 1. Pendahuluan

Modul ini digunakan untuk mengelola penyaluran dana ZIS (Zakat, Infak, Shodaqoh) melalui lembaga intermediary dengan mekanisme approval berjenjang berdasarkan jumlah transaksi dan klasifikasi tier lembaga intermediary, sesuai dengan standar PSAK 409.

## 2. Struktur Approval

### Matrix Approval Customizable (Customizable Approval Matrix)

Jumlah dan jenis approval yang diperlukan dapat dikonfigurasi fleksibel berdasarkan:
- **Range Jumlah Transaksi**:
  - Under Rp 50,000,000
  - Rp 50,000,000 - Rp 200,000,000
  - Over Rp 200,000,000
  - Custom range (dapat ditentukan sendiri)
- **Tier Intermediary**:
  - Tier 1 (Established with Excellent Track Record)
  - Tier 2 (Established with Good Track Record)
  - Tier 3 (New or Unproven Institution)
- **Kebutuhan Physical Approval**:
  - Require Physical Approval 1-4 (Approval fisik diperlukan untuk level tertentu)

## 3. Perubahan Terbaru: Satu Entitas Intermediary

Mulai versi ini, sistem menggunakan pendekatan satu entitas untuk intermediary institution. Artinya:
- Satu record intermediary institution sekarang juga berfungsi sebagai supplier/vendor
- Tidak perlu lagi membuat dua entitas terpisah
- Field "Supplier/Vendor" pada disbursement request sekarang diisi otomatis
- Ini menyederhanakan proses dan mengurangi redundansi data

**Cara Kerja:**
- Sistem mencari aturan matrix yang cocok berdasarkan kombinasi jumlah transaksi, tier lembaga, dan kebutuhan physical approval
- Jika ditemukan aturan aktif yang sesuai, jumlah approval yang diperlukan dan kebutuhan physical approval ditentukan sesuai dengan aturan matrix tersebut
- Jika tidak ditemukan aturan aktif, sistem akan menggunakan logika default
- Aturan dengan status **Active** yang akan digunakan dalam perhitungan approval
- Perubahan pada aturan matrix langsung berlaku untuk disbursement request baru yang dibuat setelah konfigurasi diupdate
- Jika physical approval diperlukan, approval digital dan fisik harus disetujui sebelum lanjut ke approval berikutnya

## 4. Konfigurasi Intermediary Institution

### 4.1 Membuat Intermediary Institution
1. Login sebagai user dengan hak akses administrator atau manager
2. Akses menu: **ZIS Intermediary Disbursement > Intermediary Management > Intermediary Institutions**
3. Klik **Create**
4. Isi informasi lembaga:
   - **Name**: Nama lembaga perantara
   - **Tier**: Pilih tier (Tier 1, 2, atau 3)
   - **Status**: Aktif/Non-aktif
   - **Deskripsi**: Informasi tambahan tentang lembaga
   - **Kontak**: Informasi kontak person
   - **Alamat**: Alamat lengkap lembaga
5. Klik **Save**

Catatan: Setelah dibuat, lembaga ini juga otomatis terdaftar sebagai supplier/vendor dalam sistem akuntansi.

## 5. Konfigurasi Matrix Approval (Untuk Admin)

### 5.1 Akses Menu Matrix Approval
1. Login sebagai user dengan hak akses administrator atau manager
2. Akses menu: **ZIS Intermediary Disbursement > Approval Matrix > Approval Matrix Configuration**

### 5.2 Membuat Aturan Baru
1. Klik **Create**
2. Pilih **Amount Range**:
   - **Under Rp 50,000,000**: Jika jumlah transaksi kurang dari Rp 50 juta
   - **Rp 50,000,000 - Rp 200,000,000**: Jika jumlah transaksi antara Rp 50 juta hingga Rp 200 juta
   - **Over Rp 200,000,000**: Jika jumlah transaksi lebih dari Rp 200 juta
   - **Custom**: Jika ingin menentukan range sendiri
3. Pilih **Intermediary Tier**: Pilih tier 1, 2, atau 3
4. Isi **Required Approval Count**: Jumlah approval yang diperlukan
5. Jika **Amount Range** dipilih **Custom**:
   - Isi **Minimum Amount**: Jumlah minimum range (misal: Rp 25,000,000)
   - Isi **Maximum Amount**: Jumlah maksimum range (misal: Rp 75,000,000)
   - Jika tidak ada batas maksimum, biarkan **Maximum Amount** kosong atau isi dengan 0
6. Centang **Active** jika ingin aturan segera diterapkan
7. Klik **Save**

### 3.3 Contoh Penggunaan Custom Range
Berikut beberapa contoh penggunaan custom range:
- **Range Rp 25Jt - Rp 75Jt**: Atur **Min Amount** ke Rp 25,000,000 dan **Max Amount** ke Rp 75,000,000
- **Range Di atas Rp 300Jt**: Atur **Min Amount** ke Rp 300,000,001 dan biarkan **Max Amount** kosong
- **Range Rp 100Jt - Rp 150Jt**: Atur **Min Amount** ke Rp 100,000,000 dan **Max Amount** ke Rp 150,000,000

### 3.4 Prioritas Aturan
- Sistem akan mencocokkan jumlah transaksi dengan range yang didefinisikan
- Aturan dengan range **Custom** akan diprioritaskan jika jangka waktunya lebih spesifik daripada range default
- Jika ada lebih dari satu aturan yang cocok, sistem akan menggunakan aturan pertama yang ditemukan
- Pastikan tidak ada overlap range yang bisa menyebabkan kebingungan dalam penentuan approval count

### 3.5 Mengelola Aturan
- Klik pada aturan untuk mengedit
- Gunakan checkbox **Active** untuk menonaktifkan aturan tanpa menghapusnya
- Filter menggunakan tombol **Active Rules** atau **Inactive Rules**

## 4. Setup Awal

### 4.1 Intermediary Institution
1. Akses menu: **ZIS Intermediary Disbursement > Intermediary Management > Intermediary Institutions**
2. Klik **Create**
3. Isi informasi:
   - **Name**: Nama lembaga intermediary
   - **Tier Classification**: Pilih Tier 1, Tier 2, atau Tier 3
   - **Contact Person**: Nama kontak utama
   - **Phone/Email**: Informasi kontak
   - **Address**: Alamat lengkap
   - **Description**: Deskripsi singkat lembaga
   - **MOU Attached**: Tandai jika MOU sudah dilampirkan
   - **Performance Score**: Skor kinerja (0-100)
   - **Last Evaluation Date**: Tanggal evaluasi terakhir
4. Upload dokumen legal jika ada
5. Klik **Save**

## 5. Proses Pengajuan Penyaluran

### 5.1 Membuat Disbursement Request
1. Akses menu: **ZIS Intermediary Disbursement > Disbursement Requests > Disbursement Requests**
2. Klik **Create**
3. Isi informasi utama:
   - **Intermediary Institution**: Pilih lembaga intermediary dari daftar
   - **Supplier/Vendor**: Pilih kontak vendor dari intermediary tersebut
   - **Account**: Pilih akun PSAK 409 yang sesuai (jika tidak otomatis terisi)
   - **Journal**: Pilih journal untuk transaksi
   - **Program Name**: Nama program penyaluran ZIS
   - **Amount**: Jumlah dana yang akan disalurkan
   - **Request Date**: Tanggal pengajuan
   - **Required by Date**: Tanggal dana dibutuhkan
   - **Description**: Deskripsi singkat keperluan penyaluran
4. Klik **Save**

### 5.2 Melampirkan Dokumen
1. Pada form disbursement request, klik tab **Attachments**
2. Klik **Add** untuk menambahkan file
3. Upload semua dokumen pendukung (proposal, RAB, MOU, dll)
4. Klik **Save**

### 5.3 Submit Request
1. Pastikan semua informasi telah lengkap dan dokumen telah dilampirkan
2. Klik tombol **Submit for Approval**
3. Sistem akan otomatis menentukan jumlah approval yang diperlukan berdasarkan:
   - Jumlah transaksi
   - Tier lembaga intermediary
   - **Matrix approval yang telah dikonfigurasi**
   - Jika tidak ditemukan aturan, sistem akan menggunakan logika default
4. Request akan masuk ke status **Pending Approval 1**

## 6. Proses Approval

### 6.1 Untuk Approver Level 1
1. Login sebagai user dengan hak **ZIS Intermediary Approver**
2. Buka disbursement request yang perlu diapprove
3. Anda akan melihat tombol:
   - **Approve Level 1** (jika status pending approval 1 dan Anda adalah approver yang ditugaskan)
   - **Reject Level 1** (jika Anda ingin menolak)
4. Setelah approve/reject, sistem akan:
   - Melanjutkan ke approval berikutnya, atau
   - Mengembalikan ke pengaju jika ditolak

### 6.2 Lanjut Approval (Level 2-4)
1. Proses serupa terjadi untuk approval level 2, 3, dan 4
2. Sistem akan melanjutkan ke level berikutnya setelah jumlah approval yang diperlukan tercapai
3. Jika jumlah approval yang diperlukan telah terpenuhi, status menjadi **Approved**

## 7. Penyelesaian dan Penyaluran

### 7.1 Menandai sebagai Paid
1. Hanya user dengan hak **ZIS Intermediary Manager** yang dapat menandai sebagai paid
2. Klik tombol **Mark as Paid** pada disbursement request yang statusnya **Approved**
3. Isi **Disbursement Date** jika belum terisi
4. Klik **Save**

### 7.2 Laporan dan Monitoring
1. Gunakan search view untuk filter berdasarkan status
2. Gunakan grouping untuk melihat data berdasarkan:
   - Intermediary
   - Status
   - Bulan request
3. Lihat **Disbursement Requests** pada form lembaga intermediary untuk melihat history penyaluran

## 8. Penanganan Kesalahan dan Reset

### 8.1 Jika Request Ditolak
1. Status akan menjadi **Rejected**
2. User dengan hak **ZIS Intermediary Manager** bisa klik **Reset to Draft**
3. Pengaju bisa mengedit dan mengajukan ulang

### 8.2 Edit Request di Draft
1. Hanya bisa diedit saat status masih **Draft**
2. Setelah submit, request tidak bisa diedit kecuali dikembalikan ke draft

## 9. Role dan Hak Akses Pengguna

Sistem ZIS Intermediary Disbursement dilengkapi dengan sistem Role-Based Access Control (RBAC) untuk memastikan kontrol internal yang ketat sesuai dengan prinsip-prinsip manajemen risiko. Berikut adalah role-role yang terdefinisi dalam sistem:

### A. ZIS Intermediary User
- **Deskripsi**: User dengan akses dasar ke fitur-fitur ZIS intermediary
- **Hak Akses Dasar**: Mengakses fitur akuntansi dasar
- **Fungsi**:
  - Membuat disbursement request baru
  - Mengirim request untuk approval
  - Melihat request yang dibuat sendiri

### B. ZIS Intermediary Approver
- **Deskripsi**: Approver dengan hak untuk menyetujui request penyaluran
- **Hak Akses Tambahan**: Mewarisi semua hak dari ZIS Intermediary User
- **Fungsi**:
  - Melihat request yang menunggu approval
  - Menyetujui request di level 1-3 (bergantung pada konfigurasi approval matrix)
  - Melakukan rejection terhadap request
  - Melihat intermediary institutions

### C. ZIS Intermediary Manager
- **Deskripsi**: Manager dengan akses penuh ke fitur-fitur ZIS intermediary
- **Hak Akses Tambahan**: Mewarisi semua hak dari ZIS Intermediary Approver
- **Fungsi**:
  - Semua fungsi dari ZIS Approver
  - Melakukan approval di level 4 (jika diperlukan)
  - Menandai request sebagai "Paid" (sudah dibayar)
  - Mengakses konfigurasi approval matrix
  - Melihat semua request (tidak hanya yang menunggu approval dari mereka)
  - Mereset request yang ditolak ke status draft

### Hubungan Hirarki Role:
- `ZIS Intermediary Manager` > `ZIS Intermediary Approver` > `ZIS Intermediary User`
- Tiap role tingkat atas mewarisi semua hak dari role di bawahnya
- Ini menciptakan sistem kontrol internal yang ketat sesuai dengan prinsip-prinsip manajemen risiko dan segregation of duties

### Penjelasan Segregation of Duties:
Sistem ini dirancang untuk memastikan bahwa tidak ada satu orang pun yang bisa mengontrol seluruh proses penyaluran ZIS dari awal hingga akhir. Dengan adanya pembagian role:
- **User** hanya bisa membuat request,
- **Approver** hanya bisa menyetujui request (tidak bisa membuatnya)
- **Manager** bisa menyelesaikan proses (tandai sebagai paid) dan memiliki akses penuh

## 10. Hybrid Approval System

### 10.1 Digital and Physical Approval
Sistem ini mendukung pendekatan hybrid approval yang menggabungkan approval digital di sistem Odoo dan approval fisik dengan dokumen.
- **Digital Approval**: Dilakukan langsung di sistem Odoo dengan menekan tombol approve level tertentu
- **Physical Approval**: Ditandai dengan upload dokumen yang berisi tanda tangan atau bukti approval fisik

### 10.2 Upload Dokumen Approval Fisik
1. Buka disbursement request di **ZIS Intermediary Disbursement > Disbursement Requests**
2. Klik tab **Physical Approval Documents**
3. Upload dokumen approval fisik untuk masing-masing level di mana physical approval diperlukan:
   - **Physical Approval 1**: Dokumen untuk level 1
   - **Physical Approval 2**: Dokumen untuk level 2
   - **Physical Approval 3**: Dokumen untuk level 3
   - **Physical Approval 4**: Dokumen untuk level 4
4. Pastikan dokumen berisi bukti bahwa approval fisik telah disetujui
5. Klik **Save** setelah upload

### 10.3 Status Approval
- **Pending**: Approval belum dilakukan
- **Pending Physical Approval**: Approval digital sudah dilakukan, tapi physical approval masih menunggu
- **Physical Approved**: Dokumen fisik telah diupload dan disetujui
- **Approved**: Baik digital maupun physical approval (jika diperlukan) telah selesai

### 10.4 Workflow Hybrid Approval
1. Approval digital dan fisik bisa berjalan secara paralel
2. Suatu level hanya dianggap selesai jika:
   - Approval digital disetujui, DAN
   - Jika physical approval diperlukan, maka physical approval juga harus disetujui
3. Jika physical approval tidak diperlukan (berdasarkan konfigurasi matrix), maka hanya approval digital yang diperlukan

## 11. Best Practice

1. Selalu lengkapi dokumen sebelum submit
2. Pastikan tier intermediary telah ditentukan dengan benar
3. Monitor jumlah approval yang diperlukan melalui field **Required Approval Count**
4. Gunakan menu **Approval Matrix Configuration** untuk menyesuaikan aturan approval dengan kebijakan organisasi
5. Lakukan pengecekan data secara berkala
6. **Untuk Admin:**
   - Buat aturan approval matrix yang jelas dan tidak saling tumpang tindih
   - Gunakan fitur **Active/Inactive** untuk menguji aturan baru sebelum diterapkan sepenuhnya
   - Gunakan custom range untuk kebutuhan khusus organisasi
   - Lakukan backup konfigurasi secara berkala
7. **Untuk Pengguna Umum:**
   - Pahami matrix approval yang berlaku sebelum membuat request
   - Pastikan jumlah transaksi dicantumkan dengan akurat
   - Konsultasikan dengan admin jika ada ketidakjelasan dalam jumlah approval yang diperlukan
   - Pastikan dokumen fisik diupload jika physical approval diperlukan

## 12. Integrasi dengan Modul Accounting

### 12.1 Pembuatan Jurnal Otomatis
- Setelah status disbursement request menjadi **Paid**, sistem akan membuat jurnal accounting otomatis (jika fungsi ini telah diimplementasikan)
- Pastikan bahwa:
  - Akun accounting telah di-setup dengan benar di PSAK 409 compliant structure
  - Journal yang dipilih sesuai dengan jenis transaksi
  - Pengaturan akun liability dan akun distribusi telah sesuai dengan standar PSAK 409

### 12.2 Validasi Transaksi
- Cek jurnal yang dibuat di **Accounting > Journal Entries** untuk validasi
- Pastikan jumlah dan akun yang terlibat sesuai dengan jumlah disbursement dan kebijakan akuntansi
- Monitor perubahan saldo akun ZIS untuk memastikan akurasi catatan keuangan

---

**Catatan Penting**: Proses penyaluran ZIS harus tetap memperhatikan prinsip amanah sesuai PSAK 409, karena dana ZIS bukan merupakan aset organisasi melainkan liability yang harus didistribusikan sesuai ketentuan. Juga, sistem ini mendukung pendekatan hybrid approval yang menggabungkan approval digital dan fisik, sehingga organisasi dapat memenuhi kebutuhan legalitas sambil tetap menjaga efisiensi proses approval.