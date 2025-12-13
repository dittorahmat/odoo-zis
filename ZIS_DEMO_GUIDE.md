# Panduan Instalasi dan Demo Modul ZIS Intermediary Disbursement

## Ringkasan
Panduan ini menjelaskan langkah-langkah untuk menginstal modul ZIS Intermediary Disbursement, mengkonfigurasi sistem dengan data demo, dan melakukan demo proses penyaluran ZIS dengan berbagai peran pengguna.

## Prasyarat
- Instalasi Odoo 19 dengan modul `base_accounting_kit` dan `zis_demo`
- Hak akses administrator untuk menginstal modul

## Langkah 1: Instalasi Modul

### A. Instal Modul Utama
1. Login sebagai administrator
2. Navigasi ke menu `Apps`
3. Cari dan instal modul berikut:
   - `zis_demo` (jika belum terinstal)
   - `zis_intermediary_disbursement`
   - `zis_intermediary_disbursement_demo`

## Langkah 2: Verifikasi Konfigurasi

### A. Verifikasi Chart of Accounts
1. Navigasi ke menu: `Accounting` > `Configuration` > `Chart of Accounts`
2. Pastikan akun berikut tersedia:
   - Zakat yang Harus Didistribusikan (210001)
   - Infak yang Harus Didistribusikan (220001)
   - Shodaqoh yang Harus Didistribusikan (230001)
   - Jurnal Penyaluran Amanah (PSA)

### B. Verifikasi Intermediary Institution
1. Navigasi ke menu: `ZIS Intermediary Disbursement` > `Intermediary Management` > `Intermediary Institutions`
2. Pastikan tiga lembaga berikut telah terdaftar:
   - Lembaga Amil Zakat Nasional Sejahtera (Tier 1)
   - Yayasan Peduli Ummat Mandiri (Tier 2)
   - Komunitas Berbagi Berkah (Tier 3)

## Langkah 3: Verifikasi Data Demo

### A. Cek Disbursement Requests
1. Navigasi ke menu: `ZIS Intermediary Disbursement` > `Disbursement Requests`
2. Pastikan data berikut telah tersedia:
   - ZIS-DR-00001 (Tier 1, Rp 75Jt, pending approval 2)
   - ZIS-DR-00002 (Tier 2, Rp 150Jt, pending approval 3)
   - ZIS-DR-00003 (Tier 3, Rp 250Jt, sudah paid)
   - ZIS-DR-00004 (Tier 2, Rp 45Jt, sudah paid)
   - ZIS-DR-00005 (Tier 1, Rp 120Jt, approved)
   - ZIS-DR-00006 (Tier 3, Rp 85Jt, hybrid approval)

### B. Cek Approval Matrix Configuration
1. Navigasi ke menu: `ZIS Intermediary Disbursement` > `Approval Matrix Configuration`
2. Pastikan konfigurasi matriks approval telah terisi sesuai skenario

## Langkah 4: Verifikasi User Demo

### A. Cek User yang Telah Dibuat
Sistem secara otomatis akan membuat user demo berikut setelah instalasi modul `zis_intermediary_disbursement_demo`:
1. **ZIS User**: `ahmad@zis_demo.local` (password: `ahmad123`)
2. **ZIS Approver**: `siti@zis_demo.local` (password: `siti123`)
3. **ZIS Manager**: `budi@zis_demo.local` (password: `budi123`)

### B. Verifikasi Hak Akses
1. Login sebagai administrator
2. Navigasi ke: `Settings` > `Users & Companies` > `Users`
3. Klik masing-masing user untuk memverifikasi grup yang telah ditetapkan:
   - Ahmad Zakat: Harus termasuk dalam grup `ZIS Intermediary User`
   - Siti Approval: Harus termasuk dalam grup `ZIS Intermediary Approver`
   - Budi Manager: Harus termasuk dalam grup `ZIS Intermediary Manager`

## Langkah 5: Demo Proses Approval

### A. Demo Sebagai ZIS User
1. Login sebagai `ahmad@zis_demo.local` (password: `ahmad123`)
2. Navigasi ke menu: `ZIS Intermediary Disbursement` > `Disbursement Requests`
3. Klik "Create" untuk membuat request baru
4. Isi form:
   - Intermediary Institution: Pilih salah satu dari daftar
   - Program Name: "Demo Penyaluran ZIS"
   - Amount: Masukkan jumlah (misalnya 100,000,000)
   - Description: "Demo penyaluran ZIS untuk keperluan pelatihan"
   - Date Required: Tanggal yang diinginkan
5. Klik "Save" lalu "Submit for Approval"
6. Perhatikan bahwa status berubah menjadi "Pending Approval 1"

### B. Demo Sebagai ZIS Approver
1. Logout dan login sebagai `siti@zis_demo.local` (password: `siti123`)
2. Navigasi ke menu: `ZIS Intermediary Disbursement` > `Disbursement Requests`
3. Klik filter "Pending My Approval" 
4. Pilih request yang menunggu approval (seharusnya bisa melihat request yang dibuat oleh ZIS User)
5. Klik request dan klik tombol "Approve Level 1"
6. Status akan berubah menjadi "Pending Approval 2"

### C. Demo Sebagai ZIS Manager
1. Logout dan login sebagai `budi@zis_demo.local` (password: `budi123`)
2. Navigasi ke menu: `ZIS Intermediary Disbursement` > `Disbursement Requests`
3. Klik filter "Pending My Approval" 
4. Pilih request yang menunggu approval
5. Lakukan approval sampai selesai
6. Setelah semua approval selesai, klik tombol "Mark as Paid"
7. Perhatikan bahwa status berubah menjadi "Paid"

## Langkah 6: Demo Hybrid Approval (Digital + Fisik)

### A. Membuat Request dengan Physical Approval
1. Login sebagai ZIS User (ahmad@zis_demo.local)
2. Buat request baru ke intermediary Tier 3
3. Karena amount dan tier, request ini akan otomatis memiliki kebutuhan physical approval sesuai approval matrix

### B. Proses Approval Digital dan Fisik
1. Proses approval digital dilakukan oleh ZIS Approver dan Manager
2. Proses physical approval dilakukan dengan upload dokumen pendukung
3. Kedua proses (digital dan fisik) harus selesai sebelum request bisa lanjut ke approval berikutnya

## Troubleshooting

### Issue 1: User tidak bisa login
- **Solusi**: Pastikan modul `zis_intermediary_disbursement_demo` telah terinstal dan demo data telah dimuat

### Issue 2: Tidak bisa melihat request tertentu
- **Solusi**: Periksa record rules dan pastikan user termasuk dalam grup yang benar

### Issue 3: Tidak bisa melakukan approval
- **Solusi**: Pastikan user ID di approval level sesuai dengan user yang sedang login

### Issue 4: Menu tidak muncul
- **Solusi**: Periksa hak akses grup dan pastikan grup memiliki akses ke menu yang diperlukan

## Best Practices

1. **Penggunaan Password**: Ganti password default sebelum menggunakan sistem secara production
2. **Monitoring Approval**: Gunakan filter "Pending My Approval" untuk memantau request yang menunggu approval
3. **Audit Trail**: Sistem akan mencatat semua approval dan perubahan status
4. **Penggunaan Approval Matrix**: Atur approval matrix sesuai kebijakan organisasi untuk otomatisasi jumlah approval yang diperlukan

Dengan mengikuti panduan ini, Anda akan dapat sepenuhnya menggunakan dan mendemonstrasikan sistem ZIS Intermediary Disbursement dengan berbagai peran pengguna dan fitur approval yang telah dikonfigurasi.