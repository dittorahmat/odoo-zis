# Skenario Demo dan Alur Approval Penyaluran ZIS

## Gambaran Umum Sistem

Modul `ZIS Intermediary Disbursement` dirancang untuk mengelola penyaluran dana ZIS (Zakat, Infak, Shodaqoh) melalui lembaga intermediary dengan mekanisme approval berjenjang sesuai dengan standar PSAK 409.

### Tujuan Sistem
- Mengelola penyaluran dana ZIS secara akuntabel dan transparan
- Memastikan dana disalurkan melalui lembaga terpercaya
- Memberikan mekanisme approval yang proporsional berdasarkan jumlah dana dan reputasi lembaga
- Menjaga kepatuhan terhadap standar akuntansi Islam (PSAK 409)

## Skenario Demo Lengkap

### Tahap 1: Persiapan Awal

#### 1. Data Master yang Diperlukan
- **Akun Akuntansi** (sudah disediakan oleh modul `zis_demo`)
  - Akun Zakat yang Harus Didistribusikan (210001)
  - Akun Infak yang Harus Didistribusikan (220001)
  - Akun Shodaqoh yang Harus Didistribusikan (230001)
  - Jurnal Penyaluran Amanah (PSA)

- **Intermediary Institution**
  - Lembaga Amil Zakat Nasional Sejahtera (Tier 1)
  - Yayasan Peduli Ummat Mandiri (Tier 2)
  - Komunitas Berbagi Berkah (Tier 3)

#### 2. Konfigurasi Approval Matrix (Opsional)
Dapat dikonfigurasi melalui menu: **ZIS Intermediary Disbursement > Approval Matrix Configuration**

Contoh konfigurasi default:
- Jumlah < Rp 50 Juta: Maksimal 2 approval
- Jumlah Rp 50 Juta - Rp 200 Juta: Minimal 3 approval
- Jumlah > Rp 200 Juta: Maksimal 4 approval
- Tier 1: Minimal 2 approval
- Tier 2: Minimal 3 approval
- Tier 3: 4 approval wajib

### Tahap 2: Alur Approval Penyaluran

#### Skenario 1: Penyaluran untuk Lembaga Tier 1 dengan Jumlah Rp 75 Juta

**Langkah-langkah:**
1. **Membuat Disbursement Request**
   - Login sebagai User ZIS
   - Menuju ke ZIS Intermediary Disbursement > Disbursement Requests
   - Klik "Create"
   - Isi formulir:
     - Intermediary Institution: Lembaga Amil Zakat Nasional Sejahtera (Tier 1)
     - Program Name: Program Beasiswa Anak Yatim
     - Amount: Rp 75,000,000
     - Description: Distribusi zakat untuk biaya pendidikan anak-anak yatim
     - Date Required: 1 Juni 2025
   - Klik Save

2. **Submit Request**
   - Klik tombol "Submit for Approval" 
   - Status berubah menjadi "Pending Approval 1"

3. **Approval Level 1** (oleh Approver)
   - Approver login ke sistem
   - Menemukan request dengan status "Pending Approval 1"
   - Klik tombol "Approve Level 1"
   - Status berubah menjadi "Pending Approval 2"

4. **Approval Level 2** (oleh Approver)
   - Approver login ke sistem
   - Menemukan request dengan status "Pending Approval 2"
   - Klik tombol "Approve Level 2"
   - Status berubah menjadi "Pending Approval 3"

5. **Approval Level 3** (oleh Manager)
   - Manager login ke sistem
   - Menemukan request dengan status "Pending Approval 3"
   - Klik tombol "Approve Level 3"
   - Status berubah menjadi "Approved"

6. **Pembayaran**
   - Manager login ke sistem
   - Menemukan request dengan status "Approved"
   - Klik tombol "Mark as Paid"
   - Status berubah menjadi "Paid"
   - Otomatis menghasilkan jurnal akuntansi

#### Skenario 2: Penyaluran untuk Lembaga Tier 3 dengan Jumlah Rp 85 Juta (Hybrid Approval)

**Langkah-langkah:**
1. **Membuat Disbursement Request**
   - Login sebagai User ZIS
   - Menuju ke ZIS Intermediary Disbursement > Disbursement Requests
   - Klik "Create"
   - Isi formulir:
     - Intermediary Institution: Komunitas Berbagi Berkah (Tier 3)
     - Program Name: Program Bantuan Bencana Alam
     - Amount: Rp 85,000,000
     - Description: Bantuan rehabilitasi pasca bencana alam berupa zakat dan infak
     - Date Required: 1 Juli 2025
   - Klik Save

2. **Submit Request**
   - Klik tombol "Submit for Approval"
   - Status berubah menjadi "Pending Approval 1"

3. **Approval Level 1** (oleh Approver)
   - Approver login ke sistem
   - Menemukan request dengan status "Pending Approval 1"
   - Klik tombol "Approve Level 1"
   - Status berubah menjadi "Pending Approval 2"

4. **Approval Level 2** (oleh Approver)
   - Approver login ke sistem
   - Menemukan request dengan status "Pending Approval 2"
   - Klik tombol "Approve Level 2"
   - Status berubah menjadi "Pending Approval 3"

5. **Approval Level 3** (oleh Approver)
   - Approver login ke sistem
   - Menemukan request dengan status "Pending Approval 3"
   - Klik tombol "Approve Level 3"
   - Status berubah menjadi "Pending Approval 4"

6. **Approval Level 4** (oleh Manager)
   - Manager login ke sistem
   - Menemukan request dengan status "Pending Approval 4"
   - Klik tombol "Approve Level 4"
   - Status berubah menjadi "Approved"

7. **Pembayaran**
   - Manager login ke sistem
   - Menemukan request dengan status "Approved"
   - Klik tombol "Mark as Paid"
   - Status berubah menjadi "Paid"
   - Otomatis menghasilkan jurnal akuntansi

#### Skenario 3: Hybrid Approval System (Digital + Fisik)

**Fitur Hybrid Approval:**
- Sistem mendukung approval digital dan fisik secara paralel
- Approval digital wajib disetujui
- Approval fisik bersifat kondisional berdasarkan konfigurasi approval matrix
- Dokumen fisik dapat diupload ke sistem

**Contoh Implementasi:**
- Jika konfigurasi matrix menetapkan bahwa untuk transaksi Rp 85 Juta untuk Tier 3 memerlukan approval fisik, maka:
  - Approver menyetujui secara digital
  - Admin mengupload dokumen fisik ke sistem
  - Setelah kedua-duanya selesai, baru bisa naik ke approval level berikutnya
  - Jika hanya approval digital yang selesai, status tetap "Pending Approval X" meskipun digital approvalnya sudah selesai

### Tahap 3: Pelaporan dan Monitoring

#### Laporan yang Tersedia
1. **Daftar Disbursement Request**
   - Menampilkan semua request dengan status berwarna
   - Warna merah: Rejected
   - Warna hijau: Approved atau Paid
   - Warna biru: Pending Approval (1-4)

2. **Monitoring Intermediary Institution**
   - Menampilkan daftar lembaga dengan performa
   - Informasi tier, status, skor performa, tanggal evaluasi terakhir

3. **Audit Trail**
   - Setiap perubahan status dicatat
   - Setiap approval dicatat dengan waktu dan user
   - Semua aktivitas sistem tercatat

## Fungsi-Fungsi Penting dalam Sistem

### 1. Approval Matrix Configuration
- Fleksibel untuk menyeting jumlah approval berdasarkan kriteria
- Bisa dikonfigurasi oleh admin
- Mempengaruhi jumlah approval yang diperlukan saat pembuatan request

### 2. User Role Management
- **ZIS User**: Membuat dan melihat disbursement request
- **ZIS Approver**: Menyetujui request pada level 1-3
- **ZIS Manager**: Menyetujui request level 4 dan menandai pembayaran

### 3. Otomatisasi Jurnal Akuntansi
- Saat status berubah menjadi "Paid", sistem otomatis membuat jurnal akuntansi
- Berdasarkan konfigurasi account dan journal dalam request
- Sesuai dengan standar PSAK 409

## Best Practices Penggunaan Sistem

1. **Sebelum membuat request**, pastikan intermediary institution sudah terdaftar dan memiliki tier yang sesuai
2. **Gunakan approval matrix** untuk mengatur jumlah approval secara proporsional
3. **Monitor status request** secara berkala untuk memastikan proses approval berjalan lancar
4. **Pastikan user memiliki role yang sesuai** untuk melakukan approval
5. **Gunakan hybrid approval system** untuk transaksi dengan risiko tinggi

Sistem ini menawarkan pendekatan komprehensif untuk manajemen penyaluran ZIS yang akuntabel dan sesuai dengan standar akuntansi Islam, dengan fokus pada kontrol approval yang proporsional dan pelaporan yang transparan.