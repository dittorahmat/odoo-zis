# ZIS Intermediary Disbursement Module

This module provides functionality for managing ZIS (Zakat, Infak, Shodaqoh) disbursement through intermediary institutions with a comprehensive approval workflow as required by PSAK 409 standards.

## Features

- Intermediary institution management with tier classification (Tier 1, Tier 2, Tier 3)
- Multi-level approval workflow based on transaction amount and intermediary tier
- **Customizable approval matrix** - admin can configure rules for approval counts based on amount ranges and intermediary tiers
- Integration with existing ZIS accounting structure (PSAK 409 compliant)
- Document management for MOUs and other agreements
- Performance tracking for intermediary institutions
- Comprehensive audit trail and reporting

## Approval Matrix (Customizable)

The approval matrix can be customized through the Approval Matrix Configuration menu. Default configuration is based on transaction amount and intermediary tier:

### Default Rules:

**By Amount Range:**
- Amount < Rp 50,000,000: Max 2 approvals required
- Amount Rp 50,000,000 - Rp 200,000,000: Min 3 approvals required
- Amount > Rp 200,000,000: Max 4 approvals required

**By Intermediary Tier:**
- Tier 1 (Established with Excellent Track Record): Min 2 approvals
- Tier 2 (Established with Good Track Record): Min 3 approvals
- Tier 3 (New or Unproven Institution): 4 approvals required

The system uses the higher of the amount-based or tier-based approval requirement, or the value specified in the approval matrix configuration if available.

## Business Process

1. Create an intermediary institution record with tier classification (this creates both intermediary and supplier partner)
2. Configure approval matrix rules (optional, defaults will be used if not configured)
3. Submit a disbursement request specifying the intermediary and amount
4. The system automatically calculates required approval levels based on configured matrix or default rules
5. The request goes through the approval workflow with appropriate notifications
6. Once approved, the request can be marked as paid
7. Accounting entries are created automatically upon payment

## Customizable Approval Matrix

**To configure approval matrix:**

## Perubahan Terbaru (Update)

### Versi 1.1 - Satu Entitas Intermediary
Mulai versi ini, sistem menggunakan pendekatan satu entitas untuk intermediary institution. Artinya:
- Satu record intermediary institution sekarang juga berfungsi sebagai supplier/vendor
- Tidak perlu lagi membuat dua entitas terpisah
- Field "Supplier/Vendor" pada disbursement request sekarang diisi otomatis
- Ini menyederhanakan proses dan mengurangi redundansi data

### Keuntungan:
- Mengurangi kompleksitas sistem
- Mengurangi potensi kesalahan input
- Proses pembuatan disbursement request menjadi lebih sederhana
- Lebih mudah dimengerti oleh pengguna

## Business Process

1. Create an intermediary institution record with tier classification (this creates both intermediary and supplier partner)
2. Configure approval matrix rules (optional, defaults will be used if not configured)
3. Submit a disbursement request specifying the intermediary and amount
4. The system automatically calculates required approval levels based on configured matrix or default rules
5. The request goes through the approval workflow with appropriate notifications
6. Once approved, the request can be marked as paid

## Integration

This module depends on the `zis_demo` module and integrates with the existing PSAK 409 compliant accounting structure. It properly tracks amanah funds as liabilities until distribution and ensures proper accounting separation between amanah funds and operational funds of the institution.