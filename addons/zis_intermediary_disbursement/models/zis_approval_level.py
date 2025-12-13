# -*- coding: utf-8 -*-
from odoo import api, fields, models


class ZISApprovalLevel(models.Model):
    _name = 'zis.approval.level'
    _description = 'ZIS Approval Level'
    _order = 'sequence'

    name = fields.Char('Approval Level Name', required=True)
    sequence = fields.Integer('Sequence', default=1)
    description = fields.Text('Description')
    level_number = fields.Integer('Level Number')
    user_ids = fields.Many2many('res.users', string='Approvers for this Level')
    required_for_tier = fields.Selection([
        ('tier1', 'Tier 1'),
        ('tier2', 'Tier 2'),
        ('tier3', 'Tier 3'),
    ], string='Required For Tier')
    required_for_amount_above = fields.Monetary('Required For Amount Above', currency_field='company_currency_id')
    company_currency_id = fields.Many2one('res.currency', string='Company Currency', 
                                         default=lambda self: self.env.company.currency_id)
    active = fields.Boolean('Active', default=True)