# -*- coding: utf-8 -*-
from odoo import api, fields, models


class ZISApprovalMatrix(models.Model):
    _name = 'zis.approval.matrix'
    _description = 'ZIS Approval Matrix Configuration'
    
    # Klasifikasi jumlah transaksi
    amount_range = fields.Selection([
        ('under_50m', 'Under Rp 50,000,000'),
        ('50m_to_200m', 'Rp 50,000,000 - Rp 200,000,000'),
        ('over_200m', 'Over Rp 200,000,000'),
        ('custom', 'Custom Amount Range'),
    ], string='Amount Range', required=True)
    
    # Nilai batas bawah dan atas jika custom
    min_amount = fields.Monetary('Minimum Amount', currency_field='company_currency_id')
    max_amount = fields.Monetary('Maximum Amount', currency_field='company_currency_id')
    company_currency_id = fields.Many2one('res.currency', string='Currency', 
                                         default=lambda self: self.env.company.currency_id)
    
    # Tier
    intermediary_tier = fields.Selection([
        ('tier1', 'Tier 1: Established with Excellent Track Record'),
        ('tier2', 'Tier 2: Established with Good Track Record'),
        ('tier3', 'Tier 3: New or Unproven Institution'),
    ], string='Intermediary Tier', required=True)
    
    # Jumlah approval yang diperlukan
    required_approval_count = fields.Integer('Required Approval Count', default=1, required=True)

    # Field untuk menentukan apakah physical approval dibutuhkan
    require_physical_approval_1 = fields.Boolean('Require Physical Approval 1', default=False)
    require_physical_approval_2 = fields.Boolean('Require Physical Approval 2', default=False)
    require_physical_approval_3 = fields.Boolean('Require Physical Approval 3', default=False)
    require_physical_approval_4 = fields.Boolean('Require Physical Approval 4', default=False)

    # Status aktif
    active = fields.Boolean('Active', default=True)
    
    # Nama untuk keperluan tampilan
    name = fields.Char('Matrix Name', compute='_compute_name', store=True)
    
    @api.depends('amount_range', 'intermediary_tier', 'required_approval_count')
    def _compute_name(self):
        for record in self:
            # Handle case when amount_range is not yet selected (False)
            amount_selections = dict(record.fields_get(allfields=['amount_range'])['amount_range']['selection'])
            amount_label = amount_selections.get(record.amount_range, 'Unspecified Amount Range')

            # Handle case when intermediary_tier is not yet selected (False)
            tier_selections = dict(record.fields_get(allfields=['intermediary_tier'])['intermediary_tier']['selection'])
            tier_label = tier_selections.get(record.intermediary_tier, 'Unspecified Tier')

            record.name = f"{amount_label} - {tier_label} - {record.required_approval_count} Approval(s)"
    
    @api.onchange('amount_range')
    def _onchange_amount_range(self):
        """Pre-fill min/max amount based on selection"""
        if self.amount_range == 'under_50m':
            self.min_amount = 0
            self.max_amount = 49999999
        elif self.amount_range == '50m_to_200m':
            self.min_amount = 50000000
            self.max_amount = 200000000
        elif self.amount_range == 'over_200m':
            self.min_amount = 200000001
            self.max_amount = 0  # 0 indicates no upper limit
        elif self.amount_range == 'custom':
            self.min_amount = 0
            self.max_amount = 0