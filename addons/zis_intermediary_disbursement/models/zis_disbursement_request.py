# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
import logging

_logger = logging.getLogger(__name__)


class ZISDisbursementRequest(models.Model):
    _name = 'zis.disbursement.request'
    _description = 'ZIS Disbursement Request to Intermediary'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'
    
    name = fields.Char('Reference', required=True, readonly=True, default=lambda self: _('New'))
    intermediary_id = fields.Many2one('zis.intermediary.institution', string='Intermediary Institution', required=True)
    partner_id = fields.Many2one('res.partner', string='Supplier/Vendor', compute='_compute_partner_id', store=True,
                                help='The intermediary as a partner in the system')
    # Link to existing PSAK 409 accounts from zis_demo for proper accounting integration
    account_id = fields.Many2one('account.account', string='Account',
                                 domain=[('code', '=like', '110%'), ('code', '!=', '110002')],  # Amanah accounts but not cash
                                 help='PSAK 409 compliant account for this disbursement')
    journal_id = fields.Many2one('account.journal', string='Journal',
                                 domain=[('type', 'in', ['purchase', 'general'])],
                                 help='Journal for posting this disbursement transaction')
    program_name = fields.Char('Program Name', required=True)
    amount = fields.Monetary('Amount', required=True, currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', string='Currency',
                                 default=lambda self: self.env.company.currency_id)
    date_request = fields.Date('Request Date', default=fields.Date.context_today, required=True)
    date_required = fields.Date('Required by Date', help='Date by which the funds are needed')
    date_disbursed = fields.Date('Disbursement Date', help='Date when the funds were disbursed to the intermediary')
    description = fields.Text('Description')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('pending_approval_1', 'Pending Approval 1'),
        ('pending_approval_2', 'Pending Approval 2'),
        ('pending_approval_3', 'Pending Approval 3'),
        ('pending_approval_4', 'Pending Approval 4'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('paid', 'Paid'),
    ], string='State', default='draft', tracking=True)

    # Approval fields
    approval_level_1_id = fields.Many2one('res.users', 'Level 1 Approval')
    approval_level_1_date = fields.Datetime('Level 1 Approval Date')
    approval_level_1_status = fields.Selection([('pending', 'Pending'), ('approved', 'Approved'), ('rejected', 'Rejected')],
                                             string='Level 1 Status', default='pending')

    approval_level_2_id = fields.Many2one('res.users', 'Level 2 Approval')
    approval_level_2_date = fields.Datetime('Level 2 Approval Date')
    approval_level_2_status = fields.Selection([('pending', 'Pending'), ('approved', 'Approved'), ('rejected', 'Rejected')],
                                             string='Level 2 Status', default='pending')

    approval_level_3_id = fields.Many2one('res.users', 'Level 3 Approval')
    approval_level_3_date = fields.Datetime('Level 3 Approval Date')
    approval_level_3_status = fields.Selection([('pending', 'Pending'), ('approved', 'Approved'), ('rejected', 'Rejected')],
                                             string='Level 3 Status', default='pending')

    approval_level_4_id = fields.Many2one('res.users', 'Level 4 Approval')
    approval_level_4_date = fields.Datetime('Level 4 Approval Date')
    approval_level_4_status = fields.Selection([('pending', 'Pending'), ('approved', 'Approved'), ('rejected', 'Rejected')],
                                             string='Level 4 Status', default='pending')

    # Physical approval fields
    require_physical_approval_1 = fields.Boolean('Require Physical Approval 1', default=False)
    require_physical_approval_2 = fields.Boolean('Require Physical Approval 2', default=False)
    require_physical_approval_3 = fields.Boolean('Require Physical Approval 3', default=False)
    require_physical_approval_4 = fields.Boolean('Require Physical Approval 4', default=False)

    physical_approval_1_document = fields.Binary('Physical Approval 1 Document', attachment=True)
    physical_approval_1_document_name = fields.Char('Physical Approval 1 Document Name')
    physical_approval_1_date = fields.Date('Physical Approval 1 Date')
    physical_approval_1_status = fields.Selection([
        ('not_required', 'Not Required'),
        ('pending', 'Pending Physical Approval'),
        ('approved', 'Physical Approved'),
        ('rejected', 'Physical Rejected')
    ], string='Physical Approval 1 Status', default='not_required')

    physical_approval_2_document = fields.Binary('Physical Approval 2 Document', attachment=True)
    physical_approval_2_document_name = fields.Char('Physical Approval 2 Document Name')
    physical_approval_2_date = fields.Date('Physical Approval 2 Date')
    physical_approval_2_status = fields.Selection([
        ('not_required', 'Not Required'),
        ('pending', 'Pending Physical Approval'),
        ('approved', 'Physical Approved'),
        ('rejected', 'Physical Rejected')
    ], string='Physical Approval 2 Status', default='not_required')

    physical_approval_3_document = fields.Binary('Physical Approval 3 Document', attachment=True)
    physical_approval_3_document_name = fields.Char('Physical Approval 3 Document Name')
    physical_approval_3_date = fields.Date('Physical Approval 3 Date')
    physical_approval_3_status = fields.Selection([
        ('not_required', 'Not Required'),
        ('pending', 'Pending Physical Approval'),
        ('approved', 'Physical Approved'),
        ('rejected', 'Physical Rejected')
    ], string='Physical Approval 3 Status', default='not_required')

    physical_approval_4_document = fields.Binary('Physical Approval 4 Document', attachment=True)
    physical_approval_4_document_name = fields.Char('Physical Approval 4 Document Name')
    physical_approval_4_date = fields.Date('Physical Approval 4 Date')
    physical_approval_4_status = fields.Selection([
        ('not_required', 'Not Required'),
        ('pending', 'Pending Physical Approval'),
        ('approved', 'Physical Approved'),
        ('rejected', 'Physical Rejected')
    ], string='Physical Approval 4 Status', default='not_required')

    attachment_ids = fields.Many2many('ir.attachment', 'zis_disbursement_request_attachment_rel',
                                     'request_id', 'attachment_id', string='Attachments')
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)

    # Required approval count based on amount and intermediary tier
    required_approval_count = fields.Integer('Required Approval Count', compute='_compute_approval_requirements', store=True)
    current_approval_count = fields.Integer('Current Approval Count', compute='_compute_current_approvals', store=True)

    @api.depends('intermediary_id')
    def _compute_partner_id(self):
        """Automatically set partner_id from intermediary_id"""
        for request in self:
            if request.intermediary_id:
                request.partner_id = request.intermediary_id.id
            else:
                request.partner_id = False
    
    @api.depends('amount', 'intermediary_id.tier')
    def _compute_approval_requirements(self):
        """Calculate required approval count and physical approval requirements based on matrix configuration"""
        for request in self:
            # Find matching approval matrix rule
            amount_range = self._get_amount_range(request.amount)

            matrix_rule = self.env['zis.approval.matrix'].search([
                ('amount_range', '=', amount_range),
                ('intermediary_tier', '=', request.intermediary_id.tier),
                ('active', '=', True)
            ], limit=1)

            if matrix_rule:
                request.required_approval_count = matrix_rule.required_approval_count
                # Set physical approval requirements from matrix
                request.require_physical_approval_1 = matrix_rule.require_physical_approval_1
                request.require_physical_approval_2 = matrix_rule.require_physical_approval_2
                request.require_physical_approval_3 = matrix_rule.require_physical_approval_3
                request.require_physical_approval_4 = matrix_rule.require_physical_approval_4
            else:
                # Fallback logic if no rules match (using default rules)
                amount_approval_count = 0
                tier_approval_count = 0

                if request.amount < 50000000:  # < Rp 50,000,000
                    amount_approval_count = 2
                elif 50000000 <= request.amount <= 200000000:  # Rp 50M - Rp 200M
                    amount_approval_count = 3
                else:  # > Rp 200,000,000
                    amount_approval_count = 4

                if request.intermediary_id.tier == 'tier1':
                    tier_approval_count = 2
                elif request.intermediary_id.tier == 'tier2':
                    tier_approval_count = 3
                else:  # tier3
                    tier_approval_count = 4

                # Use the maximum of the two requirements
                request.required_approval_count = max(amount_approval_count, tier_approval_count)

                # Default physical approval requirements (all false in fallback)
                request.require_physical_approval_1 = False
                request.require_physical_approval_2 = False
                request.require_physical_approval_3 = False
                request.require_physical_approval_4 = False

    def _get_amount_range(self, amount):
        """Helper method to determine amount range for matrix lookup"""
        if amount < 50000000:
            return 'under_50m'
        elif 50000000 <= amount <= 200000000:
            return '50m_to_200m'
        else:
            return 'over_200m'

    @api.onchange('amount', 'intermediary_id')
    def _onchange_approval_requirements(self):
        """Auto-assign appropriate approvers based on amount and intermediary tier"""
        if self.amount and self.intermediary_id:
            required_count = self.required_approval_count

            # Get approval levels configuration - assuming we have a different model for approval levels
            # For now, we'll skip auto-assignment until we create the proper approval level model
            # Since we don't have the approval levels model fully defined, we'll focus on the core functionality
            pass
    
    @api.depends('approval_level_1_status', 'approval_level_2_status',
                 'approval_level_3_status', 'approval_level_4_status',
                 'physical_approval_1_status', 'physical_approval_2_status',
                 'physical_approval_3_status', 'physical_approval_4_status')
    def _compute_current_approvals(self):
        """Calculate current approval count considering both digital and physical approvals"""
        for request in self:
            count = 0

            # Check for complete approval at each level (both digital and physical if required)
            if request._is_level_complete(1):
                count += 1
            if request._is_level_complete(2):
                count += 1
            if request._is_level_complete(3):
                count += 1
            if request._is_level_complete(4):
                count += 1

            request.current_approval_count = count

    def _is_level_complete(self, level):
        """Check if a specific approval level is complete considering both digital and physical requirements"""
        # Check if digital approval is approved
        digital_approved = getattr(self, f'approval_level_{level}_status') == 'approved'

        # Check if physical approval is required for this level
        physical_required = getattr(self, f'require_physical_approval_{level}')

        # If physical approval is required, check if it's approved
        physical_condition = True  # Default to True if not required
        if physical_required:
            physical_condition = getattr(self, f'physical_approval_{level}_status') == 'approved'

        # Return True only if both digital is approved and physical requirement (if any) is met
        return digital_approved and physical_condition

    def _get_next_rotating_approver(self, group_ref):
        """Get the next user in rotation for a specific group"""
        group = self.env.ref(group_ref)
        all_approvers = self.env['res.users'].search([
            ('groups_id', 'in', group.id)
        ]).sorted(key=lambda u: u.id)  # Urutkan berdasarkan ID untuk konsistensi rotasi

        if not all_approvers:
            # If no users found with the specified group, return default user
            return self.env.ref('base.user_admin')

        # Find the most recently created request that used an approver from this group
        last_request_with_approver = self.env['zis.disbursement.request'].search([
            '|', '|', '|',
            ('approval_level_1_id', 'in', all_approvers.ids),
            ('approval_level_2_id', 'in', all_approvers.ids),
            ('approval_level_3_id', 'in', all_approvers.ids),
            ('approval_level_4_id', 'in', all_approvers.ids)
        ], order='create_date DESC', limit=1)

        if last_request_with_approver:
            # Find who was the last approver used for any level
            last_approver_id = None
            for level_num in range(1, 5):  # Check levels 1-4
                approver_field = f'approval_level_{level_num}_id'
                if hasattr(last_request_with_approver, approver_field):
                    approver = getattr(last_request_with_approver, approver_field)
                    if approver and approver.id in all_approvers.ids:
                        last_approver_id = approver.id
                        break

            if last_approver_id and last_approver_id in all_approvers.ids:
                idx = 0
                try:
                    idx = all_approvers.ids.index(last_approver_id)
                except ValueError:
                    idx = 0

                # Return the next approver in rotation after the last one
                next_idx = (idx + 1) % len(all_approvers)
                return all_approvers[next_idx]
            else:
                # If no approver from this group was used in the last request, return the first one
                return all_approvers[0]
        else:
            # If no previous requests exist, return the first approver in the list
            return all_approvers[0]

    def _get_unique_approver_for_level(self, group_ref, excluded_user_ids):
        """Get an approver user that is different from previously assigned users for this request"""
        # Filter out None values
        excluded_user_ids = [uid for uid in excluded_user_ids if uid is not None]

        group = self.env.ref(group_ref)
        all_approvers = self.env['res.users'].search([
            ('groups_id', 'in', group.id)
        ])

        if not all_approvers:
            # If no users found with the specified group, return default user
            return self.env.ref('base.user_admin')

        # Find an approver that is not in the excluded list
        available_approvers = all_approvers.filtered(lambda u: u.id not in excluded_user_ids)

        if available_approvers:
            # Get the next rotating approver from the available ones
            # Find the last assigned request in the system for rotation
            last_assigned_request = self.env['zis.disbursement.request'].search([
                '|', '|', '|',
                ('approval_level_1_id', 'in', available_approvers.ids),
                ('approval_level_2_id', 'in', available_approvers.ids),
                ('approval_level_3_id', 'in', available_approvers.ids),
                ('approval_level_4_id', 'in', available_approvers.ids)
            ], order='create_date DESC', limit=1)

            if last_assigned_request:
                # Check which of the available approvers was used last
                last_used_approver = self.env['zis.disbursement.request'].search([
                    ('approval_level_1_id', 'in', available_approvers.ids),
                    ('id', '!=', self.id)  # Exclude this request if we're updating an existing one
                ], order='create_date DESC', limit=1)

                if last_used_approver:
                    last_approver_id = last_used_approver.approval_level_1_id.id
                    idx = 0
                    try:
                        idx = available_approvers.ids.index(last_approver_id)
                    except ValueError:
                        idx = 0

                    # Return the next approver in rotation
                    next_idx = (idx + 1) % len(available_approvers)
                    return available_approvers[next_idx]
                else:
                    # If no previous approver exists among available ones, return the first
                    return available_approvers[0]
            else:
                # If no previous request exists, return the first available approver
                return available_approvers[0]
        else:
            # If all approvers are already assigned to this request, just return the first one from the whole group
            # This shouldn't happen in normal circumstances but let's handle it gracefully
            return all_approvers[0]

    def _schedule_approval_activity(self, level, approver_id, request_name):
        """Schedule an activity for the specified approval level"""
        if approver_id:
            level_names = {
                1: _("Level 1"),
                2: _("Level 2"),
                3: _("Level 3"),
                4: _("Level 4")
            }

            level_name = level_names.get(level, str(level))

            self.activity_schedule(
                'mail.mail_activity_data_todo',
                user_id=approver_id.id,
                note=_('Request %s requires your approval at %s') % (request_name, level_name),
                summary=_('ZIS Disbursement Request Approval Required - Level %d') % level
            )
    
    @api.model
    def create(self, vals_list):
        # Handle both single record creation (dict) and multiple record creation (list of dicts)
        if isinstance(vals_list, dict):
            vals_list = [vals_list]

        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('zis.disbursement.request') or _('New')

        return super(ZISDisbursementRequest, self).create(vals_list)

    def action_submit(self):
        """Submit the disbursement request for approval"""
        for request in self:
            if not request.attachment_ids:
                raise ValidationError(_("Please attach the required documents before submitting."))

            if not request.intermediary_id:
                raise ValidationError(_("Please select an intermediary institution for this disbursement."))

            # Set the state to the first pending approval level based on requirements
            if request.required_approval_count >= 1:
                request.state = 'pending_approval_1'
                request.approval_level_1_status = 'pending'

                # Assign approvers dynamically based on rotation and unique user requirements
                # For now, we'll assign users using rotation and ensuring unique user per level
                # In a real system, this would use more complex logic to select approvers
                if not request.approval_level_1_id:
                    # Find the next available approver for level 1 using rotation
                    level_1_approver = request._get_next_rotating_approver('zis_intermediary_disbursement.group_zis_intermediary_approver')
                    request.approval_level_1_id = level_1_approver.id

                if request.required_approval_count >= 2 and not request.approval_level_2_id:
                    # Find the next available approver for level 2 (different from level 1)
                    level_2_approver = request._get_unique_approver_for_level(
                        'zis_intermediary_disbursement.group_zis_intermediary_approver',
                        [request.approval_level_1_id.id if request.approval_level_1_id else None]
                    )
                    request.approval_level_2_id = level_2_approver.id

                if request.required_approval_count >= 3 and not request.approval_level_3_id:
                    # Find the next available approver for level 3 (different from level 1 and 2)
                    level_3_approver = request._get_unique_approver_for_level(
                        'zis_intermediary_disbursement.group_zis_intermediary_approver',
                        [
                            request.approval_level_1_id.id if request.approval_level_1_id else None,
                            request.approval_level_2_id.id if request.approval_level_2_id else None
                        ]
                    )
                    request.approval_level_3_id = level_3_approver.id

                if request.required_approval_count >= 4 and not request.approval_level_4_id:
                    # Find manager for level 4 (different from level 1, 2, and 3 if they are also managers)
                    level_4_approver = request._get_unique_approver_for_level(
                        'zis_intermediary_disbursement.group_zis_intermediary_manager',
                        [
                            request.approval_level_1_id.id if request.approval_level_1_id else None,
                            request.approval_level_2_id.id if request.approval_level_2_id else None,
                            request.approval_level_3_id.id if request.approval_level_3_id else None
                        ]
                    )
                    request.approval_level_4_id = level_4_approver.id
            else:
                request.state = 'approved'

            # Send notification to the first approver
            if request.approval_level_1_id:
                request.message_subscribe([request.approval_level_1_id.partner_id.id])
                request.message_post(
                    body=_("Disbursement request %s submitted for your approval.") % request.name,
                    partner_ids=[request.approval_level_1_id.partner_id.id]
                )

                # Schedule activity for the assigned approver at level 1
                request._schedule_approval_activity(1, request.approval_level_1_id, request.name)
    
    def action_approve_level_1(self):
        """Approve at level 1"""
        for request in self:
            if request.state != 'pending_approval_1':
                raise ValidationError(_("This request is not pending Level 1 approval."))

            request.approval_level_1_id = self.env.user
            request.approval_level_1_date = fields.Datetime.now()
            request.approval_level_1_status = 'approved'

            # Check if physical approval is required for level 1
            if request.require_physical_approval_1:
                # If physical approval is required but not yet approved, stay in pending_approval_1
                # The state will change when physical approval is also completed
                # We still continue workflow but with awareness that physical approval is pending
                pass
            else:
                # Physical approval not required for level 1, so check if we can advance
                # Only advance if physical approval is not required OR if it's already approved
                if not request.require_physical_approval_1 or request.physical_approval_1_status == 'approved':
                    # Move to next approval level or approve if not needed
                    if request.current_approval_count >= request.required_approval_count:
                        request.state = 'approved'
                    elif request.required_approval_count >= 2:
                        request.state = 'pending_approval_2'
                        request.approval_level_2_status = 'pending'

                        # Notify level 2 approver
                        if request.approval_level_2_id:
                            request.message_subscribe([request.approval_level_2_id.partner_id.id])
                            request.message_post(
                                body=_("Disbursement request %s approved by Level 1. Awaiting your approval.") % request.name,
                                partner_ids=[request.approval_level_2_id.partner_id.id]
                            )

                            # Schedule activity for the assigned approver at level 2
                            request._schedule_approval_activity(2, request.approval_level_2_id, request.name)

    def action_reject_level_1(self):
        """Reject at level 1"""
        for request in self:
            if request.state != 'pending_approval_1':
                raise ValidationError(_("This request is not pending Level 1 approval."))

            request.approval_level_1_id = self.env.user
            request.approval_level_1_date = fields.Datetime.now()
            request.approval_level_1_status = 'rejected'
            request.state = 'rejected'

    def action_approve_level_2(self):
        """Approve at level 2"""
        for request in self:
            if request.state != 'pending_approval_2':
                raise ValidationError(_("This request is not pending Level 2 approval."))

            request.approval_level_2_id = self.env.user
            request.approval_level_2_date = fields.Datetime.now()
            request.approval_level_2_status = 'approved'

            # Check if physical approval is required for level 2
            if request.require_physical_approval_2:
                # If physical approval is required but not yet approved, stay in pending_approval_2
                pass
            else:
                # Physical approval not required for level 2, so check if we can advance
                if not request.require_physical_approval_2 or request.physical_approval_2_status == 'approved':
                    # Move to next approval level or approve if not needed
                    if request.current_approval_count >= request.required_approval_count:
                        request.state = 'approved'
                    elif request.required_approval_count >= 3:
                        request.state = 'pending_approval_3'
                        request.approval_level_3_status = 'pending'

                        # Notify level 3 approver
                        if request.approval_level_3_id:
                            request.message_subscribe([request.approval_level_3_id.partner_id.id])
                            request.message_post(
                                body=_("Disbursement request %s approved by Level 1 & 2. Awaiting your approval.") % request.name,
                                partner_ids=[request.approval_level_3_id.partner_id.id]
                            )

                            # Schedule activity for the assigned approver at level 3
                            request._schedule_approval_activity(3, request.approval_level_3_id, request.name)

    def action_reject_level_2(self):
        """Reject at level 2"""
        for request in self:
            if request.state != 'pending_approval_2':
                raise ValidationError(_("This request is not pending Level 2 approval."))

            request.approval_level_2_id = self.env.user
            request.approval_level_2_date = fields.Datetime.now()
            request.approval_level_2_status = 'rejected'
            request.state = 'rejected'

    def action_approve_level_3(self):
        """Approve at level 3"""
        for request in self:
            if request.state != 'pending_approval_3':
                raise ValidationError(_("This request is not pending Level 3 approval."))

            request.approval_level_3_id = self.env.user
            request.approval_level_3_date = fields.Datetime.now()
            request.approval_level_3_status = 'approved'

            # Check if physical approval is required for level 3
            if request.require_physical_approval_3:
                # If physical approval is required but not yet approved, stay in pending_approval_3
                pass
            else:
                # Physical approval not required for level 3, so check if we can advance
                if not request.require_physical_approval_3 or request.physical_approval_3_status == 'approved':
                    # Move to next approval level or approve if not needed
                    if request.current_approval_count >= request.required_approval_count:
                        request.state = 'approved'
                    elif request.required_approval_count >= 4:
                        request.state = 'pending_approval_4'
                        request.approval_level_4_status = 'pending'

                        # Notify level 4 approver
                        if request.approval_level_4_id:
                            request.message_subscribe([request.approval_level_4_id.partner_id.id])
                            request.message_post(
                                body=_("Disbursement request %s approved by Level 1, 2 & 3. Awaiting your approval.") % request.name,
                                partner_ids=[request.approval_level_4_id.partner_id.id]
                            )

                            # Schedule activity for the assigned approver at level 4
                            request._schedule_approval_activity(4, request.approval_level_4_id, request.name)

    def action_reject_level_3(self):
        """Reject at level 3"""
        for request in self:
            if request.state != 'pending_approval_3':
                raise ValidationError(_("This request is not pending Level 3 approval."))

            request.approval_level_3_id = self.env.user
            request.approval_level_3_date = fields.Datetime.now()
            request.approval_level_3_status = 'rejected'
            request.state = 'rejected'

    def action_approve_level_4(self):
        """Approve at level 4"""
        for request in self:
            if request.state != 'pending_approval_4':
                raise ValidationError(_("This request is not pending Level 4 approval."))

            request.approval_level_4_id = self.env.user
            request.approval_level_4_date = fields.Datetime.now()
            request.approval_level_4_status = 'approved'

            # Check if physical approval is required for level 4
            if request.require_physical_approval_4:
                # If physical approval is required but not yet approved, stay in pending_approval_4
                # The state will change to 'approved' only when physical approval is also completed
                if request.physical_approval_4_status != 'approved':
                    # Update status bar to indicate that physical approval is still pending
                    pass  # Continue waiting for physical approval
                else:
                    # Both digital and physical approvals are complete for level 4
                    request.state = 'approved'
            else:
                # Physical approval not required for level 4, so request is approved
                request.state = 'approved'

    def action_reject_level_4(self):
        """Reject at level 4"""
        for request in self:
            if request.state != 'pending_approval_4':
                raise ValidationError(_("This request is not pending Level 4 approval."))

            request.approval_level_4_id = self.env.user
            request.approval_level_4_date = fields.Datetime.now()
            request.approval_level_4_status = 'rejected'
            request.state = 'rejected'

    def action_update_physical_approval_1(self):
        """Update physical approval status for level 1"""
        for request in self:
            # Check if digital approval is required before considering physical approval complete
            if request.approval_level_1_status == 'approved':
                if request.require_physical_approval_1 and request.physical_approval_1_document:
                    request.physical_approval_1_status = 'approved'
                    if not request.physical_approval_1_date:
                        request.physical_approval_1_date = fields.Date.today()

                    # Check if all required approvals (digital and physical) are complete
                    if request._is_level_complete(1):
                        # Move to next approval level if needed
                        if request.current_approval_count >= request.required_approval_count:
                            request.state = 'approved'
                        elif request.required_approval_count >= 2 and request.state == 'pending_approval_1':
                            request.state = 'pending_approval_2'
                            request.approval_level_2_status = 'pending'

    def action_update_physical_approval_2(self):
        """Update physical approval status for level 2"""
        for request in self:
            # Check if digital approval is required before considering physical approval complete
            if request.approval_level_2_status == 'approved':
                if request.require_physical_approval_2 and request.physical_approval_2_document:
                    request.physical_approval_2_status = 'approved'
                    if not request.physical_approval_2_date:
                        request.physical_approval_2_date = fields.Date.today()

                    # Check if all required approvals (digital and physical) are complete
                    if request._is_level_complete(2):
                        # Check if we need to advance the state based on overall approval count
                        if request.current_approval_count >= request.required_approval_count:
                            request.state = 'approved'

    def action_update_physical_approval_3(self):
        """Update physical approval status for level 3"""
        for request in self:
            # Check if digital approval is required before considering physical approval complete
            if request.approval_level_3_status == 'approved':
                if request.require_physical_approval_3 and request.physical_approval_3_document:
                    request.physical_approval_3_status = 'approved'
                    if not request.physical_approval_3_date:
                        request.physical_approval_3_date = fields.Date.today()

                    # Check if all required approvals (digital and physical) are complete
                    if request._is_level_complete(3):
                        # Check if we need to advance the state based on overall approval count
                        if request.current_approval_count >= request.required_approval_count:
                            request.state = 'approved'

    def action_update_physical_approval_4(self):
        """Update physical approval status for level 4"""
        for request in self:
            # Check if digital approval is required before considering physical approval complete
            if request.approval_level_4_status == 'approved':
                if request.require_physical_approval_4 and request.physical_approval_4_document:
                    request.physical_approval_4_status = 'approved'
                    if not request.physical_approval_4_date:
                        request.physical_approval_4_date = fields.Date.today()

                    # Check if all required approvals (digital and physical) are complete
                    if request._is_level_complete(4):
                        request.state = 'approved'

    @api.onchange('physical_approval_1_document')
    def _onchange_physical_approval_1_document(self):
        """Auto-update physical approval 1 status when document is uploaded"""
        if self.physical_approval_1_document and self.approval_level_1_status == 'approved':
            self.physical_approval_1_status = 'approved'
            if not self.physical_approval_1_date:
                self.physical_approval_1_date = fields.Date.today()

    @api.onchange('physical_approval_2_document')
    def _onchange_physical_approval_2_document(self):
        """Auto-update physical approval 2 status when document is uploaded"""
        if self.physical_approval_2_document and self.approval_level_2_status == 'approved':
            self.physical_approval_2_status = 'approved'
            if not self.physical_approval_2_date:
                self.physical_approval_2_date = fields.Date.today()

    @api.onchange('physical_approval_3_document')
    def _onchange_physical_approval_3_document(self):
        """Auto-update physical approval 3 status when document is uploaded"""
        if self.physical_approval_3_document and self.approval_level_3_status == 'approved':
            self.physical_approval_3_status = 'approved'
            if not self.physical_approval_3_date:
                self.physical_approval_3_date = fields.Date.today()

    @api.onchange('physical_approval_4_document')
    def _onchange_physical_approval_4_document(self):
        """Auto-update physical approval 4 status when document is uploaded"""
        if self.physical_approval_4_document and self.approval_level_4_status == 'approved':
            self.physical_approval_4_status = 'approved'
            if not self.physical_approval_4_date:
                self.physical_approval_4_date = fields.Date.today()

    def action_mark_paid(self):
        """Mark the request as paid after payment is made and create accounting entries"""
        for request in self:
            if request.state != 'approved':
                raise ValidationError(_("Request must be approved before marking as paid."))

            # Create accounting entry for the disbursement
            if request.journal_id and request.account_id:
                # Find the appropriate liability account based on intermediary type
                # For now, we'll use a simple approach - in practice, you might need more complex logic
                liability_account = False

                if request.intermediary_id.name and 'zakat' in request.intermediary_id.name.lower():
                    # Find zakat liability account from zis_demo
                    liability_account = self.env['account.account'].search([
                        ('code', '=', '210001'),  # Zakat yang Harus Didistribusikan
                        ('company_ids', 'in', self.env.company.id)
                    ], limit=1)
                elif request.intermediary_id.name and 'infak' in request.intermediary_id.name.lower():
                    liability_account = self.env['account.account'].search([
                        ('code', '=', '220001'),  # Infak yang Harus Didistribusikan
                        ('company_ids', 'in', self.env.company.id)
                    ], limit=1)
                elif request.intermediary_id.name and 'shodaqoh' in request.intermediary_id.name.lower():
                    liability_account = self.env['account.account'].search([
                        ('code', '=', '230001'),  # Shodaqoh yang Harus Didistribusikan
                        ('company_ids', 'in', self.env.company.id)
                    ], limit=1)

                # Default to a general liability account if specific one not found
                if not liability_account:
                    liability_account = self.env['account.account'].search([
                        ('code', '=like', '210%'),  # General amanah liability
                        ('company_ids', 'in', self.env.company.id)
                    ], limit=1)

                # Use cash/bank account for the intermediary payment
                cash_account = self.env['account.account'].search([
                    ('code', '=like', '10000%'),  # Cash or bank accounts
                    ('company_ids', 'in', self.env.company.id)
                ], limit=1)

                if liability_account and cash_account:
                    # Create journal entry for disbursement
                    move_vals = {
                        'date': fields.Date.today(),
                        'ref': f'Disbursement to {request.intermediary_id.name}: {request.program_name}',
                        'journal_id': request.journal_id.id,
                        'line_ids': [
                            (0, 0, {
                                'account_id': liability_account.id,
                                'name': f'Reduction of liability for {request.program_name}',
                                'debit': 0,
                                'credit': request.amount,
                                'partner_id': request.partner_id.id,
                            }),
                            (0, 0, {
                                'account_id': cash_account.id,
                                'name': f'Payment to intermediary {request.intermediary_id.name}',
                                'debit': request.amount,
                                'credit': 0,
                                'partner_id': request.partner_id.id,
                            })
                        ]
                    }

                    # Create the accounting entry
                    move = self.env['account.move'].create(move_vals)
                    move.action_post()  # Post the journal entry

            request.state = 'paid'

    def action_reset_to_draft(self):
        """Reset the request to draft state"""
        for request in self:
            if request.state != 'rejected':
                raise ValidationError(_("Request can only be reset if it's rejected."))
            request.write({
                'state': 'draft',
                'approval_level_1_id': False,
                'approval_level_1_date': False,
                'approval_level_1_status': 'pending',
                'approval_level_2_id': False,
                'approval_level_2_date': False,
                'approval_level_2_status': 'pending',
                'approval_level_3_id': False,
                'approval_level_3_date': False,
                'approval_level_3_status': 'pending',
                'approval_level_4_id': False,
                'approval_level_4_date': False,
                'approval_level_4_status': 'pending',
            })