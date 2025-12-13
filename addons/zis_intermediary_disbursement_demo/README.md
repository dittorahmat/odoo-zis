# ZIS Intermediary Disbursement Demo Module

This module provides sample data to demonstrate the functionality of the ZIS Intermediary Disbursement module with PSAK 409 compliance.

## Data Included

The module includes:

1. **Intermediary Institutions**:
   - Three sample intermediary institutions with different tiers (Tier 1, Tier 2, Tier 3)
   - Complete profile information for each intermediary institution

2. **Disbursement Requests**:
   - Sample requests with different states (draft, pending approval, approved, paid)
   - Requests linked to different intermediary tiers
   - Sample requests with physical approval requirements

3. **Approval Matrix Configurations**:
   - Default approval matrix rules for different amount ranges and intermediary tiers
   - Configuration examples for hybrid approval system (digital and physical)

## How to Use

1. Install the `zis_intermediary_disbursement_demo` module after installing:
   - `zis_demo` (for PSAK 409 compliant accounting setup)
   - `zis_intermediary_disbursement` (main functionality module)

2. The demo data will be automatically loaded

3. Navigate to:
   - ZIS Intermediary Disbursement > Intermediary Management > Intermediary Institutions to view sample institutions
   - ZIS Intermediary Disbursement > Disbursement Requests to view sample requests
   - ZIS Intermediary Disbursement > Approval Matrix Configuration to view sample matrix configurations

## Purpose

This module serves as:
- Sample data for demonstration purposes
- Testing data for development
- Reference for data structure and relationships
- Training material for users learning the system