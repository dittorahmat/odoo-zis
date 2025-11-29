# Sample Data and Report Reading Guide for ZIS Accounting (PSAK 409 Compliant)

This document explains the PSAK 409 compliant sample data created by the zis_demo module and how to interpret the various reports based on the ZIS accounting guide.

**Key PSAK 409 Concept**: In accordance with PSAK 409, dana zakat, infak, and shodaqoh are treated as **amanah** (trust) belonging to the recipients (mustahik), not as assets of the organization. These funds are recorded as **liabilities** until properly distributed.

## Sample Transactions (PSAK 409 Compliant)

The zis_demo module creates the following PSAK 409 compliant sample transactions:

### 1. Amanah Donations Received (Dana Amanah Masuk)
- **JE001**: Zakat received in amanah cash (Rp 2,000,000) - 30 days ago
  - Debit: Kas Amanah Zakat Rp 2,000,000 (Asset - increase in amanah cash)
  - Credit: Zakat yang Harus Didistribusikan Rp 2,000,000 (Liability - obligation to distribute)

- **JE002**: Infak received via amanah bank transfer (Rp 5,000,000) - 28 days ago
  - Debit: Rekening Amanah Zakat Rp 5,000,000 (Asset - increase in amanah bank funds)
  - Credit: Infak yang Harus Didistribusikan Rp 5,000,000 (Liability - obligation to distribute)

- **JE003**: Shodaqoh received in amanah cash (Rp 1,500,000) - 25 days ago
  - Debit: Kas Amanah Zakat Rp 1,500,000 (Asset - increase in amanah cash)
  - Credit: Shodaqoh yang Harus Didistribusikan Rp 1,500,000 (Liability - obligation to distribute)

### 2. Internal Amanah Fund Movements
- **JE004**: Transfer from amanah cash to amanah bank (Rp 4,000,000) - 20 days ago
  - Debit: Rekening Amanah Zakat Rp 4,000,000 (Asset - increase in amanah bank)
  - Credit: Kas Amanah Zakat Rp 4,000,000 (Asset - decrease in amanah cash)

### 3. Amanah Disbursements (Penyaluran Amanah - Reduces Liability)
- **JE005**: Zakat disbursement of Rp 1,000,000 (15 days ago)
  - Debit: Beban Distribusi Zakat Rp 1,000,000 (Expense - cost of distribution)
  - Credit: Kas Amanah Zakat Rp 1,000,000 (Asset - decrease in amanah cash)
  - Credit: Zakat yang Harus Didistribusikan Rp 1,000,000 (Liability - reduce obligation)

- **JE006**: Infak disbursement of Rp 3,000,000 (10 days ago)
  - Debit: Beban Distribusi Infak Rp 3,000,000 (Expense - cost of distribution)
  - Credit: Rekening Amanah Zakat Rp 3,000,000 (Asset - decrease in amanah bank)
  - Credit: Infak yang Harus Didistribusikan Rp 3,000,000 (Liability - reduce obligation)

### 4. Non-Cash Amanah Donations
- **JE007**: Carpet donation valued at Rp 1,500,000 (5 days ago)
  - Debit: Aset Non-Tunai Amanah Rp 1,500,000 (Asset - increase in non-cash amanah asset)
  - Credit: Zakat yang Harus Didistribusikan Rp 1,500,000 (Liability - obligation to distribute)

## How to Read Reports (PSAK 409 Compliant)

### 1. General Ledger (Buku Besar)
Path: `Accounting > Reports > General Ledger`

**How to read:**
- Filter by account groups to see amanah vs operational transactions
- Example: Filter by "Amanah Zakat" group to see all zakat-related transactions
- Example: Filter by "Distribusi Zakat" group to see liability transactions
- Shows detailed debits, credits, and running balances
- View by date range to analyze specific periods

**What to look for:**
- Liability accounts (Zakat/Infak/Shodaqoh yang Harus Didistribusikan) show total amanah obligations
- Amanah asset accounts (Kas Amanah Zakat, Rekening Amanah Zakat) show available funds to distribute
- Operational accounts show organizational expenses and income (not amanah funds)

### 2. Trial Balance (Neraca Saldo)
Path: `Accounting > Reports > Trial Balance`

**How to read:**
- Shows ending balances for all accounts
- Liability accounts with credit balances represent total amanah obligations to distribute
- Amanah asset accounts show resources held as trust for mustahik
- Operational accounts show organizational financial position separate from amanah

**Key Focus Areas:**
- Verify that total amanah liabilities match total amanah assets (PSAK 409 requirement)
- Check that operational funds are separate from amanah funds
- Confirm liability accounts accurately reflect distribution obligations

### 3. Profit & Loss (Laporan Laba Rugi for ZIS - PSAK 409 Compliant)
Path: `Accounting > Reports > Financial Reports > Profit and Loss`

**How to read:**
- Operational Income section shows organizational income (Pendapatan Amil)
- Operational Expense section shows organizational costs (Beban Operasional Amil)
- **Important**: Amanah funds are NOT shown as income since they're liabilities per PSAK 409
- Net income reflects organizational performance, not amanah fund performance
- Focus on operational efficiency rather than fund totals (which are liabilities)

### 4. Cash/Bank Books (Operational Only)
Path:
- `Accounting > Reporting > Cash Book` (for operational cash - Kas Operasional Amil)
- `Accounting > Reporting > Bank Book` (for operational bank - Rekening Operasional Amil)

**How to read:**
- Shows only operational cash/bank movement, NOT amanah funds
- For amanah cash/bank tracking, use General Ledger filtered by amanah accounts
- Shows opening and closing balances for organizational operational funds
- Helps reconcile operational cash/bank with actual organizational balances

### 5. Journal Reports
Path: `Accounting > Configuration > Journals` → Select Journal → Print → General Journal

**How to use:**
- Review amanah journals (AAB, AAC, RPA, PSA) to verify PSAK 409 compliance
- Check that all amanah receipts increase liability accounts
- Verify that all amanah disbursements reduce both asset and liability accounts
- Confirm operational transactions are properly separated from amanah transactions

### 6. Day Book (Amanah Activities)
Path: `Accounting > Reporting > Day Book`

**How to read:**
- Shows daily transactions filtered by journal
- Use to track daily amanah receipt activities (filter by Penerimaan Amanah journal - RPA)
- Use to track daily amanah disbursement activities (filter by Penyaluran Amanah journal - PSA)
- Separate tracking for operational vs amanah activities

## Key Performance Indicators from Reports (PSAK 409 Compliant)

1. **Total Amanah Obligations**: Sum of liability accounts (Zakat/Infak/Shodaqoh yang Harus Didistribusikan)
2. **Total Amanah Distributed**: Sum of distribution expense accounts (Beban Distribusi Zakat, Infak, Shodaqoh)
3. **Outstanding Distribution Obligations**: Liability balances showing funds still to be distributed
4. **Operational Efficiency**: Operational expenses vs operational income (Pendapatan Amil)
5. **Amanah Asset Tracking**: Total assets held as amanah (cash, bank, non-cash assets)

## Example Analysis (PSAK 409 Compliant)

Based on the sample data:
- Total Amanah Obligations (Liabilities):
  - Zakat yang Harus Didistribusikan: 2,000,000 (JE001) + 1,500,000 (JE007 non-cash) = 3,500,000
  - Infak yang Harus Didistribusikan: 5,000,000 (JE002) = 5,000,000
  - Shodaqoh yang Harus Didistribusikan: 1,500,000 (JE003) = 1,500,000
  - Total liability obligations: 10,000,000

- Total Amanah Distributed:
  - Zakat: 1,000,000 (JE005)
  - Infak: 3,000,000 (JE006)
  - Total distributed: 4,000,000

- Outstanding Obligations:
  - Total obligations: 10,000,000
  - Minus distributed: 4,000,000
  - Remaining to distribute: 6,000,000

- Amanah Assets Available for Distribution:
  - Amanah Cash: Started with 2M + 1.5M = 3.5M, minus distributed 1M = 2.5M remaining
  - Amanah Bank: Started with 5M, plus transfer from cash 4M = 9M, minus distributed 3M = 6M remaining
  - Non-cash assets: 1.5M (carpet)
  - Total amanah assets: 2.5M + 6M + 1.5M = 10M
  - Note: Total amanah assets should equal total amanah liability obligations (PSAK 409 requirement)

This provides a clear picture of the amanah obligations and how they are properly tracked as liabilities under PSAK 409, with proper segregation from operational funds.