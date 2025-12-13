# Panduan Demo Lengkap Modul ZIS Intermediary Disbursement

## Informasi Login Demo

### User yang Telah Dibuat Secara Otomatis
Modul `zis_intermediary_disbursement_demo` telah membuat user-user demo berikut:

**ZIS User (Pembuat Request):**
- Nama Lengkap: Ahmad Zakat
- Email/Login: `ahmad@zis_demo.local`
- Password: `ahmad123`
- Peran: Membuat dan mengirim disbursement request

**ZIS Approver Level 1:**
- Nama Lengkap: Siti Level 1
- Email/Login: `siti1@zis_demo.local`
- Password: `siti123`
- Peran: Menyetujui disbursement request di level 1

**ZIS Approver Level 2:**
- Nama Lengkap: Siti Level 2
- Email/Login: `siti2@zis_demo.local`
- Password: `siti123`
- Peran: Menyetujui disbursement request di level 2

**ZIS Approver Level 3:**
- Nama Lengkap: Siti Level 3
- Email/Login: `siti3@zis_demo.local`
- Password: `siti123`
- Peran: Menyetujui disbursement request di level 3

**ZIS Manager:**
- Nama Lengkap: Budi Manager
- Email/Login: `budi@zis_demo.local`
- Password: `budi123`
- Peran: Menyetujui disbursement request di level 4 dan menandai pembayaran

## Skema Approval Berjenjang

Setiap disbursement request mengikuti alur approval berdasarkan jumlah dana dan tier intermediary institution:

- **Level 1 Approval**: Ditangani oleh user dengan peran ZIS Approver (contoh: `siti1@zis_demo.local`)
- **Level 2 Approval**: Ditangani oleh user dengan peran ZIS Approver (contoh: `siti2@zis_demo.local`)
- **Level 3 Approval**: Ditangani oleh user dengan peran ZIS Approver (contoh: `siti3@zis_demo.local`)
- **Level 4 Approval**: Ditangani oleh user dengan peran ZIS Manager (contoh: `budi@zis_demo.local`)

## Demonstrasi Sistem

### Skenario 1: Alur Approval Lengkap (Tier 1, Rp 75 Juta)

1. **Login sebagai ZIS User:**
   - Username: `ahmad@zis_demo.local`
   - Password: `ahmad123`
   - Buka menu: `ZIS Intermediary Disbursement` > `Disbursement Requests`
   - Klik "Create" dan isi form:
     - Intermediary Institution: Lembaga Amil Zakat Nasional Sejahtera (Tier 1)
     - Program Name: "Demo Program Beasiswa Anak Yatim"
     - Amount: 75000000
     - Description: "Demo distribusi zakat untuk biaya pendidikan anak-anak yatim"
     - Date Required: Tanggal yang diinginkan
   - Klik "Save" lalu "Submit for Approval"

2. **Login sebagai ZIS Approver Level 1:**
   - Username: `siti1@zis_demo.local`
   - Password: `siti123`
   - Buka menu: `ZIS Intermediary Disbursement` > `Disbursement Requests`
   - Klik filter "Pending My Approval"
   - Pilih request yang sesuai dan klik tombol "Approve Level 1"

3. **Login sebagai ZIS Approver Level 2:**
   - Username: `siti2@zis_demo.local`
   - Password: `siti123`
   - Buka menu: `ZIS Intermediary Disbursement` > `Disbursement Requests`
   - Klik filter "Pending My Approval"
   - Pilih request yang sesuai dan klik tombol "Approve Level 2"

4. **Login sebagai ZIS Approver Level 3:**
   - Username: `siti3@zis_demo.local`
   - Password: `siti123`
   - Buka menu: `ZIS Intermediary Disbursement` > `Disbursement Requests`
   - Klik filter "Pending My Approval"
   - Pilih request yang sesuai dan klik tombol "Approve Level 3"

5. **Login sebagai ZIS Manager:**
   - Username: `budi@zis_demo.local`
   - Password: `budi123`
   - Buka menu: `ZIS Intermediary Disbursement` > `Disbursement Requests`
   - Klik filter "Pending My Approval" atau cari request dengan status "Approved"
   - Klik tombol "Mark as Paid" untuk menyelesaikan proses

### Skenario 2: Hybrid Approval (Digital + Fisik)

Beberapa request otomatis akan memerlukan approval fisik selain approval digital berdasarkan:
- Jumlah dana yang diminta
- Tier dari intermediary institution

Dalam kasus seperti ini:
1. Approver tetap menyetujui secara digital
2. Admin atau staff harus mengupload dokumen fisik ke sistem
3. Kedua approval (digital dan fisik) harus selesai sebelum request bisa lanjut ke approval berikutnya

### Skenario 3: Approval Matrix Configuration

Sistem menggunakan Approval Matrix Configuration yang dapat diakses melalui:
- Menu: `ZIS Intermediary Disbursement` > `Approval Matrix Configuration`

Konfigurasi ini menentukan berapa banyak approval yang diperlukan berdasarkan:
- Rentang jumlah dana (contoh: <Rp 50jt, Rp 50jt-Rp 200jt, >Rp 200jt)
- Tier dari intermediary institution (Tier 1, 2, atau 3)

## Verifikasi Data Demo

Setelah instalasi modul `zis_intermediary_disbursement_demo`, periksa bahwa data berikut telah tersedia:

1. **Intermediary Institution:**
   - Lembaga Amil Zakat Nasional Sejahtera (Tier 1)
   - Yayasan Peduli Ummat Mandiri (Tier 2)
   - Komunitas Berbagi Berkah (Tier 3)

2. **Disbursement Requests dengan berbagai status:**
   - Draft, Submitted, Pending Approval 1-4, Approved, Paid, Rejected

3. **Approval Matrix Configuration** telah diatur sesuai skenario default

## Troubleshooting Umum

### Issue 1: Tidak bisa login
- Pastikan modul `zis_intermediary_disbursement_demo` telah terinstal
- Pastikan user belum dihapus secara manual

### Issue 2: User tidak melihat request yang seharusnya
- Pastikan user login dengan akun yang benar sesuai peran
- Cek bahwa request sudah dikaitkan dengan user yang benar di approval level

### Issue 3: Error constraint saat menghapus user
- Ini karena beberapa record mungkin masih terkait dengan user yang akan dihapus
- Solusi: Hapus dulu record yang terkait baru kemudian hapus user

## Best Practices

1. **Gunakan user yang berbeda** untuk masing-masing level approval untuk mencerminkan kontrol internal yang ketat
2. **Gunakan Approval Matrix** untuk mengotomatisasi jumlah approval yang diperlukan
3. **Aktifkan Hybrid Approval** untuk transaksi dengan risiko tinggi
4. **Gunakan fitur audit trail** untuk melacak semua perubahan dan approval

Dengan menggunakan panduan ini, Anda dapat menunjukkan sistem ZIS Intermediary Disbursement secara lengkap sesuai dengan standar PSAK 409 dan prinsip pengelolaan ZIS yang profesional dan akuntabel.