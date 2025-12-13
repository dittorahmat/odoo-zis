# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class ZISIntermediary(models.Model):
    _name = 'zis.intermediary.institution'
    _description = 'ZIS Intermediary Institution'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Copy field dari res.partner secara manual untuk menghindari konflik
    name = fields.Char('Name', required=True, translate=True)
    tier = fields.Selection([
        ('tier1', 'Tier 1: Established with Excellent Track Record'),
        ('tier2', 'Tier 2: Established with Good Track Record'),
        ('tier3', 'Tier 3: New or Unproven Institution'),
    ], string='Tier Classification', default='tier3', required=True)
    is_intermediary = fields.Boolean('Is Intermediary Institution', default=True)
    description = fields.Text('Description')
    legal_docs = fields.Binary('Legal Documents', attachment=True)
    legal_docs_name = fields.Char('Legal Document Name')
    contact_person = fields.Char('Contact Person')
    phone = fields.Char('Phone')
    email = fields.Char('Email')
    address = fields.Text('Address')
    active = fields.Boolean('Active', default=True)
    mou_attached = fields.Boolean('MOU Attached')
    last_evaluation_date = fields.Date('Last Evaluation Date')
    performance_score = fields.Float('Performance Score', digits=(10, 2))
    disbursement_request_ids = fields.One2many('zis.disbursement.request', 'intermediary_id', string='Disbursement Requests')
    total_disbursed = fields.Float('Total Amount Disbursed', compute='_compute_disbursed_amount', store=True)
    status = fields.Selection([
        ('active', 'Active'),
        ('suspended', 'Suspended'),
        ('deactivated', 'Deactivated'),
    ], string='Status', default='active', required=True)
    notes = fields.Text('Notes')
    supplier_rank = fields.Integer('Supplier Rank', help="Supplier ranking", default=1)
    customer_rank = fields.Integer('Customer Rank', help="Customer ranking")
    vat = fields.Char('Tax ID', help="Value Added Tax number")
    company_type = fields.Selection([
        ('person', 'Individual'),
        ('company', 'Company')], string='Company Type', index=True, required=True, default='company')

    @api.model
    def create(self, vals_list):
        # Set is_intermediary to True for all new records
        if isinstance(vals_list, dict):
            vals_list = [vals_list]

        for vals in vals_list:
            vals['is_intermediary'] = True
            # Ensure it's marked as a supplier for accounting purposes
            if 'supplier_rank' not in vals or vals.get('supplier_rank', 0) == 0:
                vals['supplier_rank'] = 1

        return super(ZISIntermediary, self).create(vals_list)

    def write(self, vals):
        # Ensure supplier_rank remains set if intermediary
        if 'is_intermediary' in vals and vals['is_intermediary']:
            if 'supplier_rank' not in vals or vals.get('supplier_rank', 0) == 0:
                vals['supplier_rank'] = 1

        return super(ZISIntermediary, self).write(vals)

    @api.depends('disbursement_request_ids.amount', 'disbursement_request_ids.state')
    def _compute_disbursed_amount(self):
        for intermediary in self:
            paid_requests = self.env['zis.disbursement.request'].search([
                ('intermediary_id', '=', intermediary.id),
                ('state', '=', 'paid')
            ])
            intermediary.total_disbursed = sum(request.amount for request in paid_requests)

    @api.constrains('tier', 'performance_score')
    def _check_performance_score(self):
        for record in self:
            if record.performance_score < 0 or record.performance_score > 100:
                raise ValidationError(_("Performance score must be between 0 and 100"))

    def action_view_disbursement_requests(self):
        """Action to view associated disbursement requests"""
        action = self.env.ref('zis_intermediary_disbursement.action_zis_disbursement_requests').read()[0]
        action['domain'] = [('intermediary_id', '=', self.id)]
        return action