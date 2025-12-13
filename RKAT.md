# Panduan Penggunaan Modul Budget untuk RKAT (Rencana Kegiatan dan Anggaran Tahunan) di Odoo

## Pendahuluan
Modul `base_account_budget` di Odoo dapat digunakan untuk membuat dan mengelola RKAT (Rencana Kegiatan dan Anggaran Tahunan) secara efektif. Dokumen ini menyediakan panduan langkah-demi-langkah untuk mengimplementasikan RKAT di sistem ZIS Anda.

## Persyaratan Awal
- Modul `base_account_budget` harus aktif (telah terinstal di sistem Anda)
- Hak akses administrator atau manajer keuangan untuk mengkonfigurasi budget

## Struktur RKAT dalam Sistem Odoo

### 1. Budgetary Positions (Pos Anggaran)
Merupakan kategori anggaran utama dalam RKAT, seperti:
- Pendapatan (Zakat, Infak, Shodaqoh)
- Belanja Program (Penyaluran, Program Sosial)
- Biaya Operasional

### 2. Budget (Anggaran Tahunan)
Dokumen utama yang berisi total anggaran untuk satu periode (biasanya satu tahun)

### 3. Budget Lines (Detail Anggaran)
Item-item anggaran rinci dalam setiap pos

### 4. Analytic Accounts (Opsional)
Untuk membedakan pengeluaran berdasarkan kegiatan/program spesifik

## Langkah-Demi-Langkah Pembuatan RKAT

### Langkah 1: Setup Budgetary Positions
1. Login ke Odoo sebagai administrator
2. Buka menu: **Accounting > Configuration > Budgetary Positions**
3. Klik **Create** untuk menambah pos anggaran baru
4. Isi informasi:
   - **Name**: Nama pos anggaran (contoh: "Penyaluran Zakat", "Program Kemanusiaan")
   - **Accounts**: Pilih akun-akun yang terkait (misalnya akun pengeluaran yang relevan)
5. Ulangi untuk semua pos anggaran RKAT Anda
6. Klik **Save**

### Langkah 2: Setup Analytic Accounts (Opsional namun Disarankan)
1. Buka menu: **Accounting > Configuration > Analytic > Analytic Accounts**
2. Klik **Create** untuk menambah akun analitik
3. Isi informasi:
   - **Name**: Nama kegiatan/program (contoh: "Program Pendidikan Yatim", "Penyaluran Zakat Ramadan")
   - **Code**: Kode unik untuk identifikasi (opsional)
4. Ulangi untuk semua kegiatan dalam RKAT Anda
5. Klik **Save**

### Langkah 3: Buat Budget Tahunan (RKAT)
1. Buka menu: **Accounting > Accounting > Budgets**
2. Klik **Create** untuk membuat budget tahunan baru
3. Isi informasi umum:
   - **Name**: Nama budget (contoh: "RKAT 2025")
   - **Date From**: Tanggal awal periode (contoh: 01/01/2025)
   - **Date To**: Tanggal akhir periode (contoh: 31/12/2025)
4. Klik **Save**

### Langkah 4: Tambahkan Budget Lines (Detail RKAT)
1. Di halaman budget yang baru dibuat, klik tab **Budget Lines**
2. Klik tombol **Add a line** untuk menambahkan detail anggaran
3. Isi informasi untuk setiap baris anggaran:
   - **Budgetary Position**: Pilih pos anggaran yang telah dibuat (contoh: "Penyaluran Zakat")
   - **Date From**: Tanggal awal alokasi anggaran untuk kegiatan ini
   - **Date To**: Tanggal akhir alokasi anggaran untuk kegiatan ini
   - **Planned Amount**: Jumlah anggaran yang direncanakan (contoh: 500000000 untuk Rp 500.000.000)
   - **Analytic Account**: (Opsional) Pilih akun analitik jika ingin melacak per kegiatan
4. Ulangi untuk semua kegiatan dalam RKAT Anda
5. Klik **Save**

### Langkah 5: Proses Budget (Jika Diperlukan)
Setelah seluruh detail RKAT dimasukkan:
1. Klik tombol **Confirm** untuk mengkonfirmasi anggaran
2. Klik tombol **Approve** jika memerlukan persetujuan lebih lanjut
3. Klik tombol **Done** ketika RKAT siap digunakan

### Langkah 6: Monitoring dan Pelaporan
1. Untuk memantau realisasi RKAT, buka: **Accounting > Reporting > Management > Budgets**
2. Pilih periode yang ingin ditampilkan
3. Bandingkan Planned Amount dengan Realisasi (akan terupdate saat transaksi terjadi)
4. Laporan akan menunjukkan perbandingan antara anggaran (planned) dan realisasi (practical)

## Tips Penggunaan untuk Organisasi ZIS

### 1. Klasifikasi Anggaran
- Pisahkan antara dana amanah (Zakat, Infak, Shodaqoh) dan dana operasional organisasi
- Gunakan PSAK 409 sebagai pedoman dalam pengelolaan dana amanah

### 2. Periodisasi Anggaran
- Buat RKAT per tahun anggaran
- Tambahkan milestone bulanan atau triwulan untuk monitoring

### 3. Integrasi dengan Transaksi
- Pastikan semua transaksi keuangan dikaitkan dengan analytic account yang benar
- Ini memungkinkan pelacakan realisasi RKAT secara akurat

### 4. Revisi Anggaran
- Jika terjadi perubahan signifikan, buat budget revision atau buat budget baru
- Ikuti proses persetujuan yang sesuai dengan kebijakan organisasi

## Fitur-fitur Tambahan yang Berguna

### 1. Budget Report
- Buka **Accounting > Reporting > Management > Budgets**
- Menampilkan perbandingan antara anggaran dan realisasi

### 2. Budget Variance Analysis
- Menghitung selisih antara anggaran dan realisasi
- Berguna untuk evaluasi kinerja RKAT

### 3. Dashboard Visual
- Gunakan dashboard untuk monitoring RKAT secara visual
- Bisa ditampilkan untuk pimpinan organisasi

## Kesimpulan
Modul budget di Odoo sangat cocok untuk implementasi RKAT tanpa perlu modifikasi kode. Cukup dengan konfigurasi yang tepat, Anda dapat mengelola perencanaan kegiatan dan anggaran tahunan organisasi ZIS secara efektif dan transparan.

Dengan pendekatan ini, Anda dapat memastikan bahwa penggunaan dana ZIS tetap sesuai dengan peruntukannya dan dapat dipertanggungjawabkan secara akuntabel sesuai dengan prinsip-prinsip PSAK 409.