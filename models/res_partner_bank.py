# -*- coding: utf-8 -*-

from odoo import api, fields, models


class ResPartnerBank(models.Model):
    _inherit = 'res.partner.bank'

    branch = fields.Char(
        string='Branch / ቅርንጫፍ',
        help='Bank branch name (e.g. Bole Branch, Ghion Branch, Signal Branch)'
    )


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    bank_branch = fields.Char(
        string='Bank Branch',
        compute='_compute_bank_branch',
        inverse='_inverse_bank_branch',
        store=True,
        help='Bank branch of the employee primary bank account'
    )

    @api.depends('primary_bank_account_id', 'primary_bank_account_id.branch', 'bank_account_ids', 'bank_account_ids.branch')
    def _compute_bank_branch(self):
        for employee in self:
            acc = employee.primary_bank_account_id or (employee.bank_account_ids[:1] if employee.bank_account_ids else False)
            employee.bank_branch = acc.branch if acc and acc.branch else False

    def _inverse_bank_branch(self):
        for employee in self:
            acc = employee.primary_bank_account_id or (employee.bank_account_ids[:1] if employee.bank_account_ids else False)
            if acc:
                acc.branch = employee.bank_branch
