# Panduan Penggunaan Modul ZIS Intermediary Disbursement

## Gambaran Umum

Modul ini dirancang untuk mengelola penyaluran dana ZIS (Zakat, Infak, Shodaqoh) melalui lembaga intermediary dengan mekanisme approval berjenjang sesuai dengan standar PSAK 409.

## Peran Pengguna dan Fungsinya

### 1. ZIS User - Ahmad Zakat (`ahmad@zis_demo.local`)
- **Fungsi**: Pembuat dan pengirim disbursement request
- **Akses**:
  - Membuat disbursement request baru
  - Mengirim request ke alur approval (Submit for Approval)
  - Melihat request yang dibuat sendiri
- **Tidak bisa**: Melakukan approval terhadap request apapun

### 2. ZIS Approver - Siti Approval (`siti@zis_demo.local`)
- **Fungsi**: Melakukan approval untuk level 1-3
- **Akses**:
  - Melihat request yang menunggu approval dari mereka
  - Melakukan approval untuk Level 1-3
  - Melakukan rejection terhadap request di level 1-3
  - Melihat semua request (dengan akses terbatas tergantung konfigurasi)
- **Tidak bisa**: Melakukan approval level 4, menandai sebagai Paid

### 3. ZIS Manager - Budi Manager (`budi@zis_demo.local`)
- **Fungsi**: Melakukan approval untuk level 4 dan menandai pembayaran
- **Akses**:
  - Semua fungsi ZIS Approver
  - Melakukan approval untuk Level 4
  - Menandai request sebagai "Paid"
  - Mengakses semua fitur dalam modul
- **Fokus**: Approval akhir dan pembayaran

## Alur Approval

### Contoh Alur Approval dengan 3 Level Approval:
1. **Pembuatan Request** oleh ZIS User (Ahmad)
2. **Submit Request** - Status berubah menjadi `Pending Approval 1`
3. **Approval Level 1** oleh ZIS Approver (Siti):
   - Klik tombol "Approve Level 1" di form request
   - Status berubah menjadi `Pending Approval 2`
4. **Approval Level 2** oleh ZIS Approver (Siti):
   - Klik tombol "Approve Level 2" di form request
   - Status berubah menjadi `Pending Approval 3`
5. **Approval Level 3** oleh ZIS Approver (Siti):
   - Klik tombol "Approve Level 3" di form request
   - Status berubah menjadi `Approved`
6. **Mark as Paid** oleh ZIS Manager (Budi):
   - Klik tombol "Mark as Paid" di form request
   - Status berubah menjadi `Paid`

### Approval Physical (Opsional)
- Dalam beberapa kasus, approval fisik juga diperlukan berdasarkan konfigurasi approval matrix
- Tab "Physical Approval Documents" menyediakan tempat untuk mengunggah dokumen pendukung
- Approval fisik harus diselesaikan sebelum request bisa naik ke level berikutnya (jika diwajibkan)

## Cara Melakukan Approval

### Sebagai ZIS Approver (Siti):
1. Login dengan akun: `siti@zis_demo.local`
2. Navigasi ke: **ZIS Intermediary Disbursement > Disbursement Requests**
3. Cari request dengan status `Pending Approval X` (di mana X adalah level yang harus Anda approve)
4. Klik request yang ingin diapprove
5. Klik tombol **"Approve Level X"** sesuai level yang benar
6. Atau klik **"Reject Level X"** jika ingin menolak request

### Sebagai ZIS Manager (Budi):
1. Login dengan akun: `budi@zis_demo.local`
2. Navigasi ke: **ZIS Intermediary Disbursement > Disbursement Requests**
3. Untuk approval level 4: Cari request dengan status `Pending Approval 4` dan klik tombol **"Approve Level 4"**
4. Untuk menandai pembayaran: Cari request dengan status `Approved` dan klik tombol **"Mark as Paid"**

## Catatan Penting

- Setiap approval akan dicatat dengan nama user dan tanggalnya untuk keperluan audit trail
- User hanya bisa melakukan approval pada level yang ditentukan dan hanya jika status request sesuai
- Approval tidak bisa dilakukan jika user tidak memiliki peran yang sesuai atau jika request tidak dalam status yang benar
- Role dibatasi berdasarkan grup keamanan Odoo untuk menjaga kontrol akses yang tepat