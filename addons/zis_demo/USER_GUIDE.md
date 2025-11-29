# How to Use ZIS Demo Module and Read Reports

## Overview
The zis_demo module provides PSAK 409 compliant sample data to demonstrate a complete ZIS (Zakat, Infak, Shodaqoh) accounting workflow using Odoo with the Base Accounting Kit. This guide explains how to navigate the data and interpret reports according to PSAK 409 standards.

**Key PSAK 409 Concept**: In accordance with PSAK 409, dana zakat, infak, and shodaqoh are treated as **amanah** (trust) belonging to the recipients (mustahik), not as assets of the organization. These funds are recorded as **liabilities** until properly distributed.

## Sample Data Structure

### Account Groups (PSAK 409 Compliant)
- **Amanah Zakat** (Code: 110-119): Group for all Zakat-related amanah accounts
- **Amanah Infak** (Code: 120-129): Group for all Infak-related amanah accounts
- **Amanah Shodaqoh** (Code: 130-139): Group for all Shodaqoh-related amanah accounts
- **Distribusi Zakat** (Code: 210-219): Group for distributable Zakat liabilities
- **Distribusi Infak** (Code: 220-229): Group for distributable Infak liabilities
- **Distribusi Shodaqoh** (Code: 230-239): Group for distributable Shodaqoh liabilities
- **Pendapatan Amil** (Code: 400-409): Group for operational income accounts
- **Beban Operasional Amil** (Code: 500-509): Group for operational expense accounts

### Chart of Accounts (PSAK 409 Compliant)
- **Amanah Cash Account**: Kas Amanah Zakat (Code: 110002) - Asset Cash (for amanah funds)
- **Amanah Bank Account**: Rekening Amanah Zakat (Code: 110003) - Asset Cash (for amanah funds)
- **Operational Cash Account**: Kas Operasional Amil (Code: 100001) - Asset Cash (for organization)
- **Operational Bank Account**: Rekening Operasional Amil (Code: 100002) - Asset Cash (for organization)
- **Liability Accounts** (PSAK 409 Core Concept):
  - Zakat yang Harus Didistribusikan (Code: 210001) - Liability Current
  - Infak yang Harus Didistribusikan (Code: 220001) - Liability Current
  - Shodaqoh yang Harus Didistribusikan (Code: 230001) - Liability Current
- **Amanah Asset Accounts**:
  - Amanah Zakat (Code: 110001) - Asset Current
  - Amanah Infak (Code: 120001) - Asset Current
  - Amanah Shodaqoh (Code: 130001) - Asset Current
- **Operational Income Accounts**:
  - Pendapatan Amil Zakat (Code: 400001) - Income Other
  - Pendapatan Amil Infak (Code: 400002) - Income Other
  - Pendapatan Amil Shodaqoh (Code: 400003) - Income Other
- **Operational Expense Accounts**:
  - Beban Distribusi Zakat (Code: 500001) - Expense
  - Beban Distribusi Infak (Code: 500002) - Expense
  - Beban Distribusi Shodaqoh (Code: 500003) - Expense
  - Beban Operasional Amil (Code: 500004) - Expense
- **Amanah Asset Account for Non-Cash Donations**:
  - Aset Non-Tunai Amanah (Code: 110004) - Asset Current

### Journals (PSAK 409 Compliant)
- **Bank Amanah Zakat** (Code: AAB): For amanah bank transactions
- **Kas Amanah Zakat** (Code: AAC): For amanah cash transactions
- **Penerimaan Amanah** (Code: RPA): For amanah receipt transactions
- **Penyaluran Amanah** (Code: PSA): For amanah disbursement transactions
- **Pendapatan Amil** (Code: PAM): For operational income recognition
- **Bank Operasional Amil** (Code: OAB): For operational bank transactions
- **Kas Operasional Amil** (Code: OAC): For operational cash transactions

### Partners (Donors and Recipients)
- **Donors**: Pak Budi Santoso, Ibu Siti Aminah, PT. Maju Jaya Abadi
- **Recipients**: Pak Ahmad Zaini, Ibu Fatimah Binti Ali, Yayasan Panti Asuhan Bakti Bangsa, CV. Pembangunan Umat

## Transaction Flow in Sample Data (PSAK 409 Compliant)

### 1. Donations Received (Dana Amanah Masuk)
The demo includes several amanah donation receipts following PSAK 409:

- **JE001**: Zakat of Rp 2,000,000 received in amanah cash (30 days ago)
  - Debit: Kas Amanah Zakat Rp 2,000,000 (Asset - increase in amanah cash)
  - Credit: Zakat yang Harus Didistribusikan Rp 2,000,000 (Liability - obligation to distribute)

- **JE002**: Infak of Rp 5,000,000 received via amanah bank transfer (28 days ago)
  - Debit: Rekening Amanah Zakat Rp 5,000,000 (Asset - increase in amanah bank funds)
  - Credit: Infak yang Harus Didistribusikan Rp 5,000,000 (Liability - obligation to distribute)

- **JE003**: Shodaqoh of Rp 1,500,000 received in amanah cash (25 days ago)
  - Debit: Kas Amanah Zakat Rp 1,500,000 (Asset - increase in amanah cash)
  - Credit: Shodaqoh yang Harus Didistribusikan Rp 1,500,000 (Liability - obligation to distribute)

- **JE004**: Transfer of Rp 4,000,000 from amanah cash to amanah bank (20 days ago) - Internal Amanah Transfer
  - Debit: Rekening Amanah Zakat Rp 4,000,000 (Asset - increase in amanah bank)
  - Credit: Kas Amanah Zakat Rp 4,000,000 (Asset - decrease in amanah cash)

### 2. Disbursements (Penyaluran Amanah - Reduces Liability)
- **JE005**: Zakat disbursement of Rp 1,000,000 (15 days ago)
  - Debit: Beban Distribusi Zakat Rp 1,000,000 (Expense - cost of distribution)
  - Credit: Kas Amanah Zakat Rp 1,000,000 (Asset - decrease in amanah cash)
  - Credit: Zakat yang Harus Didistribusikan Rp 1,000,000 (Liability - reduce obligation)

- **JE006**: Infak disbursement of Rp 3,000,000 (10 days ago)
  - Debit: Beban Distribusi Infak Rp 3,000,000 (Expense - cost of distribution)
  - Credit: Rekening Amanah Zakat Rp 3,000,000 (Asset - decrease in amanah bank)
  - Credit: Infak yang Harus Didistribusikan Rp 3,000,000 (Liability - reduce obligation)

### 3. Non-Cash Amanah Donations
- **JE007**: Carpet donation valued at Rp 1,500,000 (5 days ago)
  - Debit: Aset Non-Tunai Amanah Rp 1,500,000 (Asset - increase in non-cash amanah asset)
  - Credit: Zakat yang Harus Didistribusikan Rp 1,500,000 (Liability - obligation to distribute)

## How to View and Read Reports (PSAK 409 Compliant)

### 1. General Ledger (Buku Besar)
**Path:** `Accounting > Reports > General Ledger`

**How to use:**
- Filter by specific account groups to see amanah vs operational transactions
- Example: Filter by "Amanah Zakat" group to see all zakat-related transactions
- Example: Filter by "Distribusi Zakat" group to see liability transactions
- Set date range to analyze specific periods
- Shows individual journal entries with their debits/credits

### 2. Trial Balance (Neraca Saldo)
**Path:** `Accounting > Reports > Trial Balance`

**How to read:**
- Shows ending balances for all accounts
- Liability accounts (Zakat/Infak/Shodaqoh yang Harus Didistribusikan) show total amanah obligations
- Asset accounts show current cash/bank balances (separate for amanah vs operational)
- Amanah asset accounts show non-cash donations received
- Verifies that debits equal credits across all accounts

### 3. Profit & Loss (Laporan Laba Rugi for ZIS)
**Path:** `Accounting > Reports > Financial Reports > Profit and Loss`

**How to read:**
- Operational Income section shows organizational income (Pendapatan Amil)
- Operational Expense section shows organizational costs (Beban Operasional Amil)
- Note: Amanah funds are NOT shown as income since they're liabilities per PSAK 409
- For ZIS: Focus on operational efficiency rather than fund totals (which are liabilities)

### 4. Cash Book and Bank Book
**Paths:**
- `Accounting > Reporting > Cash Book` (for operational cash - Kas Operasional Amil)
- `Accounting > Reporting > Bank Book` (for operational bank - Rekening Operasional Amil)

**How to read:**
- Shows chronological operational cash or bank transaction history
- For amanah funds, use General Ledger filtered by amanah accounts
- Shows opening and closing balances for operational funds only
- Helps reconcile operational cash/bank with actual balances

### 5. Journal Entries Report
**Path:** `Accounting > Configuration > Journals` → Select a journal → Print → General Journal

**How to use:**
- View all entries for specific journal (Amanah Cash, Amanah Bank, etc.)
- Verify all amanah transactions follow PSAK 409 requirements
- Check that liability accounts properly track distributable funds
- Useful for auditing and compliance review

### 6. Day Book
**Path:** `Accounting > Reporting > Day Book`

**How to read:**
- Shows daily transactions filtered by journal
- Useful to track daily amanah receipt or disbursement activities
- Can filter by date range to see specific periods
- Separate tracking for amanah vs operational activities

## Key Performance Indicators (KPIs) from Reports (PSAK 409 Compliant)

### 1. Total Amanah Obligations (Liabilities)
- Sum of liability accounts (Zakat, Infak, Shodaqoh yang Harus Didistribusikan)
- Shows total obligation to distribute to mustahik
- Should match total amanah assets held by the organization

### 2. Total Amanah Distributed
- Sum of distribution expense accounts (Beban Distribusi Zakat, Infak, Shodaqoh)
- Shows total amount distributed to recipients
- Reduces both cash assets and liability obligations

### 3. Outstanding Distribution Obligations
- Liability accounts balance: Total received - Total distributed
- Shows remaining funds that must be distributed per PSAK 409
- Critical for compliance tracking

### 4. Operational Efficiency
- Operational expenses vs operational income
- Cost of collecting and distributing amanah funds
- Efficiency in fulfilling amanah obligations

### 5. Amanah Asset Tracking
- Cash and non-cash assets held as amanah
- Proper segregation from operational assets
- Complete tracking of all amanah resources

## Practical Steps to Explore the PSAK 409 Compliant Data

1. **Navigate to Accounting Module** → See your specialized amanah journals
2. **View Chart of Accounts** → Check proper segregation of amanah vs operational accounts
3. **Go to Account Groups** → Verify PSAK 409 compliant grouping (110=Zakat Amanah, 210=Distribusi, etc.)
4. **Check Journal Entries** → Verify all transactions follow liability-based recording
5. **Generate Reports** → Use filters to separate amanah and operational activities
6. **Review Liabilities** → Confirm distributable funds are properly tracked as liabilities

## Using the Data for Training

This sample data demonstrates:
- Complete amanah lifecycle following PSAK 409 standards
- Proper segregation between amanah funds and operational funds
- Liability-based accounting for distributable funds
- Proper documentation approaches for amanah transactions
- Various report types for transparency and compliance
- Separation of operational efficiency from amanah management

Use this as a template to understand how real ZIS transactions should flow through system according to PSAK 409.