# Panduan Setup RBAC (Role-Based Access Control) untuk Modul ZIS Intermediary Disbursement

## Ringkasan Peran dan Hak Akses

Sistem ZIS Intermediary Disbursement menggunakan tiga peran utama:

1. **ZIS User** - Membuat dan melihat disbursement request
2. **ZIS Approver** - Menyetujui request pada level 1-3
3. **ZIS Manager** - Menyetujui request level 4 dan menandai pembayaran

## Panduan Lengkap Setup RBAC

### 1. Membuat Grup Pengguna (User Groups)

#### A. Membuka Menu Grup Pengguna
1. Login sebagai Administrator
2. Navigasi ke: `Settings` > `Users & Companies` > `Groups`
3. Klik "Create" untuk menambah grup baru

#### B. Membuat Grup ZIS User
1. **Name:** `ZIS / User`
2. **Category:** `ZIS Access Rights` (jika belum ada, buat dulu)
3. **Application:** Pilih `ZIS Intermediary Disbursement`
4. **Menu Items:** Berikan akses ke:
   - `ZIS Intermediary Disbursement > Disbursement Requests`
   - `ZIS Intermediary Disbursement > Disbursement Requests > My Requests`
5. **Model Access Rights:**
   - `zis.disbursement.request`: Read, Write (Create, Update)
   - `zis.intermediary.institution`: Read
   - `zis.approval.matrix`: Read

#### C. Membuat Grup ZIS Approver
1. **Name:** `ZIS / Approver`
2. **Category:** `ZIS Access Rights`
3. **Application:** Pilih `ZIS Intermediary Disbursement`
4. **Menu Items:** Berikan akses ke:
   - `ZIS Intermediary Disbursement > Disbursement Requests`
   - `ZIS Intermediary Disbursement > Disbursement Requests > Pending My Approval`
   - `ZIS Intermediary Disbursement > Intermediary Management > Intermediary Institutions`
5. **Model Access Rights:**
   - `zis.disbursement.request`: Read, Write (Update)
   - `zis.intermediary.institution`: Read
   - `zis.approval.matrix`: Read
   - `zis.approval.level`: Read, Write (Update)

#### D. Membuat Grup ZIS Manager
1. **Name:** `ZIS / Manager`
2. **Category:** `ZIS Access Rights`
3. **Application:** Pilih `ZIS Intermediary Disbursement`
4. **Menu Items:** Berikan akses ke:
   - Semua item dari ZIS Approver
   - `ZIS Intermediary Disbursement > Disbursement Requests > All Requests`
   - `ZIS Intermediary Disbursement > Approval Matrix Configuration`
5. **Model Access Rights:**
   - Semua hak dari ZIS Approver
   - `zis.approval.matrix`: Read, Write (Create, Update, Delete)
   - `zis.disbursement.request`: Read, Write (Create, Update, Delete)

### 2. Menambahkan Hak Akses Record Rules

#### A. Record Rule untuk ZIS User
1. Navigasi ke: `Settings` > `Technical` > `Security` > `Record Rules`
2. Klik "Create"
3. Isi field:
   - **Name:** `ZIS Disbursement Request: Own Records`
   - **Object:** `zis.disbursement.request`
   - **Domain Force:** `[('create_uid', '=', user.id)]`
   - **Groups:** Pilih `ZIS / User`
   - **Global:** Tidak dicentang
   - **Perm Read:** ✓
   - **Perm Write:** ✓
   - **Perm Create:** ✓
   - **Perm Unlink:** ✓

#### B. Record Rule untuk ZIS Approver
1. Buat record rule baru:
   - **Name:** `ZIS Disbursement Request: Pending My Approval`
   - **Object:** `zis.disbursement.request`
   - **Domain Force:** `['|', '|', ('approval_level_1_id', '=', user.id), ('approval_level_2_id', '=', user.id), ('approval_level_3_id', '=', user.id)]`
   - **Groups:** Pilih `ZIS / Approver`
   - **Global:** Tidak dicentang
   - **Perm Read:** ✓
   - **Perm Write:** ✓

#### C. Record Rule untuk ZIS Manager
1. Buat record rule baru:
   - **Name:** `ZIS Disbursement Request: All Records`
   - **Object:** `zis.disbursement.request`
   - **Domain Force:** `[(1, '=', 1)]` (untuk akses semua record)
   - **Groups:** Pilih `ZIS / Manager`
   - **Global:** Tidak dicentang
   - **Perm Read:** ✓
   - **Perm Write:** ✓

### 3. Membuat Pengguna dan Menetapkan Grup

#### A. Membuka Menu Pengguna
1. Navigasi ke: `Settings` > `Users & Companies` > `Users`
2. Klik "Create" untuk menambah pengguna

#### B. Menambahkan Pengguna Baru
1. Isi informasi dasar (Name, Email, Login)
2. Pada tab `Access Rights`, centang `Internal User`
3. Pada tab `Groups`, pilih salah satu peran:
   - Untuk ZIS User: `ZIS / User`
   - Untuk ZIS Approver: `ZIS / Approver`
   - Untuk ZIS Manager: `ZIS / Manager`
4. Klik "Save"

#### C. Contoh Setup Pengguna
**Contoh Pengguna ZIS User:**
- Name: `Ahmad Zakat`
- Email: `ahmad@zis.org`
- Groups: `ZIS / User`

**Contoh Pengguna ZIS Approver:**
- Name: `Siti Approval`
- Email: `siti@zis.org`
- Groups: `ZIS / Approver`

**Contoh Pengguna ZIS Manager:**
- Name: `Budi Manager`
- Email: `budi@zis.org`
- Groups: `ZIS / Manager`

### 4. Pengaturan Lanjutan (Opsional)

#### A. Membuat Role-Based Dashboard
1. Untuk masing-masing peran, bisa dibuat dashboard khusus
2. Gunakan Odoo Studio atau kustom modul untuk membuat dashboard
3. Dashboard bisa menampilkan request yang relevan untuk masing-masing peran

#### B. Membuat Custom Rules Berdasarkan Divisi
1. Jika organisasi memiliki beberapa divisi ZIS, bisa menambahkan field 'division' pada model
2. Buat record rules tambahan berdasarkan divisi

### 5. Validasi Setup RBAC

#### A. Pengujian untuk ZIS User
1. Login sebagai user dengan role ZIS User
2. Pastikan hanya bisa melihat request yang dibuat sendiri
3. Pastikan bisa membuat request baru
4. Pastikan tidak bisa melihat request orang lain jika bukan miliknya

#### B. Pengujian untuk ZIS Approver
1. Login sebagai user dengan role ZIS Approver
2. Pastikan bisa melihat request yang menunggu approval dari mereka
3. Pastikan bisa melakukan approval level 1-3
4. Pastikan tidak bisa melakukan approval level 4

#### C. Pengujian untuk ZIS Manager
1. Login sebagai user dengan role ZIS Manager
2. Pastikan bisa melihat semua request
3. Pastikan bisa melakukan approval level 4
4. Pastikan bisa menandai pembayaran
5. Pastikan bisa mengakses approval matrix configuration

### 6. Troubleshooting Umum

#### Masalah: User tidak bisa mengakses menu
- **Solusi:** Pastikan grup pengguna memiliki hak akses ke model dan menu yang diperlukan

#### Masalah: User bisa melihat request yang seharusnya tidak bisa dilihat
- **Solusi:** Periksa record rules untuk memastikan domain filter sudah benar

#### Masalah: User tidak bisa melakukan approval meskipun seharusnya bisa
- **Solusi:** Pastikan user ID di approval level sesuai dengan user yang login, dan user memiliki grup yang benar

Dengan mengikuti panduan ini, Anda akan memiliki sistem RBAC yang kuat dan aman untuk modul ZIS Intermediary Disbursement, sesuai dengan kebutuhan organisasi ZIS Anda.