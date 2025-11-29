# ZIS Demo Module

This module provides PSAK 409 compliant sample data to demonstrate the flow of ZIS (Zakat, Infak, Shodaqoh) operations using the Base Accounting Kit in Odoo 19.

## Data Included

The module includes:

1. **Account Groups** (PSAK 409 Compliant):
   - Amanah Zakat (code: 110)
   - Amanah Infak (code: 120)
   - Amanah Shodaqoh (code: 130)
   - Distribusi Zakat (code: 210)
   - Pendapatan Amil (code: 400)
   - Beban Operasional Amil (code: 500)

2. **Accounts** (PSAK 409 Compliant):
   - Amanah accounts (Zakat, Infak, Shodaqoh) as Assets
   - Distribution liability accounts (Zakat, Infak, Shodaqoh yang Harus Didistribusikan)
   - Operational cash and bank accounts for the organization
   - Amil income accounts (Pendapatan Amil Zakat, Infak, Shodaqoh)
   - Operational expense accounts (Beban Distribusi and Beban Operasional)

3. **Journals** (PSAK 409 Compliant):
   - Bank Amanah Zakat (AAB) - for amanah bank transactions
   - Kas Amanah Zakat (AAC) - for amanah cash transactions
   - Penerimaan Amanah (RPA) - for amanah receipts
   - Penyaluran Amanah (PSA) - for amanah disbursements
   - Pendapatan Amil (PAM) - for operational income recognition
   - Bank Operasional Amil (OAB) - for operational bank transactions
   - Kas Operasional Amil (OAC) - for operational cash transactions

4. **Partners**:
   - Donors (customers)
   - Recipients (suppliers)

5. **Transactions**:
   - Sample journal entries for amanah donations received (PSAK 409 compliant)
   - Sample disbursements (PSAK 409 compliant)
   - Non-cash donations
   - Examples of liability tracking for distributable funds
   - Proper separation between amanah funds and operational funds

## How to Use

1. Install the `zis_demo` module
2. The PSAK 409 compliant demo data will be automatically loaded
3. Navigate to Accounting > Configuration > Chart of Accounts to see the amanah-account structure
4. Navigate to Accounting > Configuration > Journals to see the specialized journals
5. Navigate to Accounting > Reporting to view reports

## Example Flow Demonstrated (PSAK 409 Compliant)

1. Receiving amanah donations in cash and bank (recorded as liability)
2. Transferring funds between amanah cash and bank (internal transfers)
3. Disbursing funds to recipients (reduces both cash and liability)
4. Recording non-cash donations as amanah assets
5. Proper tracking of distributable funds as liabilities
6. Separation of operational income and expenses from amanah funds

## Reports to View

After installation, you can view various reports to understand the PSAK 409 compliant data:

1. Accounting > Reports > General Ledger (filtered by account groups)
2. Accounting > Reports > Trial Balance (showing amanah vs operational accounts)
3. Accounting > Reports > Financial Reports > Profit and Loss (separating amanah and operational results)
4. Accounting > Reporting > Cash Book (for operational funds)
5. Accounting > Reporting > Bank Book (for amanah bank accounts)
6. Accounting > Reports > General Ledger (viewing liability accounts for distributable funds)