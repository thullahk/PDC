from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class AccountPayment(models.Model):
    _inherit = 'account.payment'

    is_cheque_payment = fields.Boolean(string="Pay by Cheque", tracking=True)
    cheque_number = fields.Char(string="Cheque Number", tracking=True)
    cheque_date = fields.Date(string="Cheque Origin Date", tracking=True)
    cheque_expiry_date = fields.Date(string="Cheque Expiry Date", tracking=True)
    bank_name = fields.Char(string="Bank Name", compute='_compute_bank_name', store=True, tracking=True)

    @api.depends('journal_id', 'journal_id.name', 'is_cheque_payment')
    def _compute_bank_name(self):
        for payment in self:
            payment.bank_name = payment.journal_id.name if payment.is_cheque_payment and payment.journal_id else False

    @api.constrains('is_cheque_payment', 'cheque_expiry_date')
    def _check_cheque_expiry_date(self):
        for payment in self:
            if payment.is_cheque_payment and not payment.cheque_expiry_date:
                raise ValidationError(_("Cheque expiry date is required for cheque payments."))

    @api.model
    def check_cheque_systray_access(self):
        # Keep access logic fully within the 'account' module footprint.
        # 'Billing' users (Invoicing app) can see the cheque systray.
        return self.env.user.has_group('account.group_account_invoice')

    @api.model
    def get_cheque_dashboard_data(self):
        if not self.check_cheque_systray_access():
            return []

        payments = self.search([
            ('is_cheque_payment', '=', True),
            ('payment_type', '=', 'inbound'),
            ('partner_type', '=', 'customer'),
            # account.payment inherits account.move's state in Odoo 16.
            ('state', '=', 'posted'),
            ('cheque_expiry_date', '!=', False),
        ], order='cheque_expiry_date asc, id desc')

        cheque_list = []
        today = fields.Date.context_today(self)

        for payment in payments:
            days_remaining = (payment.cheque_expiry_date - today).days
            status = 'success'
            if days_remaining < 0:
                status = 'danger'
            elif days_remaining <= 3:
                status = 'warning'

            linked_invoice = payment.reconciled_invoice_ids[:1]
            cheque_list.append({
                'id': payment.id,
                'number': payment.cheque_number or 'N/A',
                'bank': payment.bank_name or 'Unknown',
                # Ensure the value is JSON-serializable for the webclient.
                'date': fields.Date.to_string(payment.cheque_expiry_date),
                'days': days_remaining,
                'amount': payment.amount,
                'currency': payment.currency_id.symbol,
                'status': status,
                'partner': payment.partner_id.display_name,
                'invoice': linked_invoice.display_name if linked_invoice else '',
            })

        return sorted(cheque_list, key=lambda item: item['days'])
