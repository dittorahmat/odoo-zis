# PRD: Hybrid Approval System for ZIS Intermediary Disbursement

## 1. Introduction/Overview

Saat ini, sistem ZIS Intermediary Disbursement hanya memiliki approval digital di Odoo. Namun, dalam praktiknya, beberapa organisasi memerlukan approval fisik dalam bentuk dokumen dengan tanda tangan hitam di atas putih sebagai bagian dari proses legalitas dan audit. Fitur hybrid approval ini akan menggabungkan approval digital di sistem Odoo dengan approval fisik yang dibuktikan dengan unggahan dokumen scan.

**Tujuan:** Memberikan fleksibilitas dalam proses approval yang tetap memenuhi kebutuhan legalitas organisasi sambil memungkinkan transisi bertahap dari sistem fisik ke digital.

## 2. Goals

1. Memungkinkan kombinasi approval digital dan fisik dalam satu alur kerja
2. Menyediakan konfigurasi fleksibel untuk menentukan kapan physical approval dibutuhkan
3. Menyimpan bukti approval fisik dalam bentuk dokumen digital
4. Menjaga integritas audit trail dengan mencatat approval digital dan fisik
5. Memungkinkan approval digital dan fisik berjalan paralel untuk efisiensi

## 3. User Stories

**Sebagai** administrator ZIS, **saya ingin** bisa mengonfigurasi kapan approval fisik diperlukan berdasarkan tier lembaga, jumlah transaksi, dan jenis program, **sehingga** saya bisa mengakomodasi kebutuhan legalitas organisasi.

**Sebagai** pembuat request penyaluran, **saya ingin** bisa tahu secara jelas apakah request saya memerlukan approval fisik atau tidak, **sehingga** saya bisa menyiapkan dokumen terkait lebih awal.

**Sebagai** approver, **saya ingin** bisa melihat dan mengunggah dokumen approval fisik ketika diperlukan, **sehingga** saya bisa menyelesaikan proses approval sesuai prosedur organisasi.

**Sebagai** auditor, **saya ingin** bisa melihat complete audit trail termasuk approval digital dan dokumen approval fisik, **sehingga** saya bisa melakukan verifikasi dengan lengkap.

## 4. Functional Requirements

1. Sistem harus memungkinkan konfigurasi approval matrix yang mencakup kebutuhan untuk physical approval berdasarkan kombinasi tier lembaga, jumlah transaksi, dan jenis program.

2. Sistem harus menambahkan field-field approval fisik ke model `zis.disbursement.request`, termasuk:
   - `require_physical_approval_1`, `require_physical_approval_2`, `require_physical_approval_3`, `require_physical_approval_4` (Boolean)
   - `physical_approval_1_document`, `physical_approval_2_document`, `physical_approval_3_document`, `physical_approval_4_document` (Binary)
   - `physical_approval_1_document_name`, `physical_approval_2_document_name`, dll. (Char)
   - `physical_approval_1_date`, `physical_approval_2_date`, dll. (Date)
   - `physical_approval_1_status`, `physical_approval_2_status`, dll. (Selection: not_required, pending, approved, rejected)

3. Sistem harus menentukan secara otomatis apakah physical approval dibutuhkan berdasarkan:
   - Tier lembaga intermediary
   - Jumlah transaksi
   - Konfigurasi matrix approval
   - Jenis program (opsional, bisa ditambahkan nanti)

4. Sistem harus menyediakan form view untuk upload dokumen approval fisik di masing-masing level approval.

5. Sistem harus menampilkan status approval (digital dan fisik) secara jelas di form disbursement request.

6. Sistem harus memungkinkan approval digital dan fisik berjalan secara paralel (bukan sekuensial).

7. Sistem harus menyimpan dokumen yang diunggah sebagai attachment di record disbursement request.

8. Sistem harus menyediakan fitur preview untuk dokumen yang telah diunggah.

9. Sistem harus menampilkan informasi apakah physical approval diperlukan atau tidak di masing-masing level.

10. Sistem harus memperbarui status global disbursement request berdasarkan kombinasi approval digital dan fisik sesuai konfigurasi matrix.

## 5. Non-Goals (Out of Scope)

1. Membuat sistem verifikasi keaslian tanda tangan di dokumen fisik
2. Membuat workflow approval yang kompleks di luar scope ZIS Intermediary Disbursement
3. Membuat sistem digital signature (tanda tangan elektronik)
4. Membuat sistem notifikasi otomatis untuk physical approval (ini bisa ditambahkan di fitur tambahan)

## 6. Design Considerations

1. Form view disbursement request harus menampilkan status approval dengan jelas dan terorganisir
2. Gunakan warna atau ikon berbeda untuk membedakan approval digital dan fisik
3. Gunakan tab atau accordion untuk mengorganisir informasi approval
4. Pastikan UI tetap bersih dan tidak terlalu kompleks meskipun ada tambahan informasi

## 7. Technical Considerations

1. Integrasi dengan modul `zis_intermediary_disbursement` yang sudah ada
2. Gunakan model extensibility (inheritance) jika memungkinkan
3. Pastikan perubahan tidak merusak fungsi-fungsi yang sudah ada
4. Gunakan attachment mechanism Odoo untuk menyimpan dokumen
5. Pastikan compliance dengan PSAK 409 tetap terjaga

## 8. Success Metrics

1. Jumlah disbursement request yang menggunakan physical approval
2. Rata-rata waktu penyelesaian approval (digital + fisik)
3. Kepuasan pengguna terhadap kemudahan menggunakan fitur hybrid approval
4. Jumlah error atau kebingungan dalam proses approval setelah implementasi

## 9. Open Questions

1. Apakah perlu ditambahkan fitur untuk menandai dokumen sebagai "telah diverifikasi" oleh admin?
2. Apakah perlu ditambahkan field keterangan tambahan untuk masing-masing level physical approval?
3. Apakah perlu diintegrasikan dengan sistem penyimpanan eksternal (misalnya cloud storage) untuk dokumen dalam jumlah besar?