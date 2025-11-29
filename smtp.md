# Konfigurasi SMTP untuk Pengiriman Email Otomatis Invoice Zakat di Odoo

## Overview
Untuk mengirim invoice zakat secara otomatis ke donatur via email, Anda perlu mengkonfigurasi SMTP server di Odoo agar sistem dapat mengirimkan email. Panduan ini menjelaskan cara konfigurasi SMTP dan mengatur pengiriman invoice otomatis.

---

## 1. Konfigurasi SMTP Server di Odoo

### Akses Menu SMTP
1. Buka Odoo sebagai Administrator
2. Navigasi ke: `Settings > General Settings > Outgoing Mail Servers`
3. Klik pada `Configure Outgoing Mail Servers`

### Tambahkan SMTP Server Baru
1. Klik tombol `Create` untuk menambahkan server SMTP baru
2. Isi informasi berikut:
   - **Name**: Nama server (contoh: "Gmail SMTP" atau "Zakat Email Server")
   - **SMTP Server**: Alamat server SMTP (contoh: smtp.gmail.com)
   - **SMTP Port**: Port server (biasanya 587 untuk TLS, 465 untuk SSL)
   - **Encryption**: Pilih TLS atau SSL sesuai konfigurasi email
   - **Username**: Email address lengkap untuk login
   - **Password**: App password (jika menggunakan Gmail, harus generate App Password)
   - **Default From**: Email yang akan ditampilkan sebagai pengirim

### Test Koneksi SMTP
1. Klik tombol `Test Connection` untuk memastikan SMTP bekerja
2. Jika sukses, server akan menyimpan konfigurasi

---

## 2. Pengaturan Email Template untuk Invoice Zakat

### Buat Template Email Otomatis
1. Akses: `Settings > Technical > Email > Email Templates`
2. Klik `Create` untuk membuat template baru
3. Isi informasi:
   - **Name**: "Invoice Zakat Otomatis"
   - **Model**: "Account Move" (untuk invoice)
   - **Subject**: "[Invoice Zakat] Donasi Anda untuk {{ object.partner_id.name }}"
   - **Body**: Template email yang akan dikirim ke donatur
   - **Report Template**: Pilih desain invoice zakat yang sudah Anda buat
   - **Auto E-mail**: Centang untuk pengiriman otomatis

### Gunakan Template dalam Automated Action
Agar template dikirim otomatis saat invoice divalidasi:
1. Akses: `Settings > Technical > Automation > Automated Actions`
2. Buat automated action baru:
   - **Model**: Account Move
   - **Trigger**: On Update
   - **Condition**: `state == 'posted'` (saat invoice disetujui)
   - **Action to Do**: Send Email
   - **Template**: Pilih template yang sudah dibuat

---

## 3. Proses Pengiriman Invoice Otomatis

### Cara Kerja Otomatis
1. Saat membuat invoice zakat, pastikan alamat email donatur terisi di contact
2. Saat invoice divalidasi (diapprove), automated action akan terpicu
3. Template email akan dikirim otomatis ke alamat email donatur
4. Invoice dalam format PDF akan dilampirkan ke email

### Proses Manual (Fallback)
Jika otomatis tidak aktif, Anda bisa:
1. Buka invoice zakat
2. Klik tombol `Send & Print`
3. Pilih `Send by Email`
4. Email akan terkirim ke contact email

---

## 4. Konfigurasi Email Server Populer

### Gmail SMTP
- **SMTP Server**: smtp.gmail.com
- **Port**: 587
- **Encryption**: TLS
- **Note**: Harus generate App Password di Google Account Settings

### Yahoo SMTP
- **SMTP Server**: smtp.mail.yahoo.com
- **Port**: 587
- **Encryption**: TLS

### Outlook/Hotmail SMTP
- **SMTP Server**: smtp-mail.outlook.com
- **Port**: 587
- **Encryption**: TLS

---

## 5. Troubleshooting SMTP

### Email Tidak Terkirim
- Pastikan SMTP server aktif dan port benar
- Periksa firewall dan blokir port
- Cek apakah App Password benar (untuk Gmail)

### Error Authentication
- Cek username/password SMTP
- Pastikan fitur "Less secure app access" atau "App Password" sudah aktif

### Template Tidak Muncul
- Pastikan model di template sesuai dengan invoice (Account Move)
- Cek apakah automated action condition sudah benar

---

## 6. Best Practice untuk ZIS

### Gunakan Email Domain Sendiri
- Gunakan domain zakat@namazis.org atau semacamnya
- Lebih profesional daripada email personal

### Template Email Personalisasi
- Sertakan nama donatur
- Sertakan ringkasan donasi
- Sertakan nomor invoice dan tanggal

### Log Pengiriman Email
- Periksa `Discuss > Sent Messages` untuk log pengiriman
- Monitor apakah semua invoice berhasil dikirim

---

## 7. Security Note
- Gunakan App Password bukan password utama email
- Batasi akses SMTP ke user yang berwenang
- Monitor pengiriman email untuk deteksi anomali