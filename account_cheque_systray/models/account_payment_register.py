from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class AccountPaymentRegister(models.TransientModel):
    _inherit = 'account.payment.register'

    is_cheque_payment = fields.Boolean(string="Pay by Cheque")
    cheque_number = fields.Char(string="Cheque Number")
    cheque_date = fields.Date(string="Cheque Origin Date")
    cheque_expiry_date = fields.Date(string="Cheque Expiry Date")
    bank_name = fields.Char(string="Bank Name", related='journal_id.name')

    def _get_cheque_payment_vals(self):
        self.ensure_one()
        if not self.is_cheque_payment:
            return {
                'is_cheque_payment': False,
                'cheque_number': False,
                'cheque_date': False,
                'cheque_expiry_date': False,
            }

        # When several invoices/bills are selected, Odoo can create one payment per document unless
        # "Group Payments" is enabled. For cheques we can't reliably assign one cheque to multiple
        # payments created in batch, so force the user to either group or process one-by-one.
        move_count = len(self.line_ids.mapped('move_id'))
        if move_count > 1 and not self.group_payment:
            if self.can_group_payments:
                raise ValidationError(_("For cheque payments, enable 'Group Payments' to register a single cheque for multiple documents, or register the payment one document at a time."))
            raise ValidationError(_("For cheque payments, please register the payment one document at a time."))

        if not self.cheque_expiry_date:
            raise ValidationError(_("Cheque expiry date is required for cheque payments."))

        return {
            'is_cheque_payment': True,
            'cheque_number': self.cheque_number,
            'cheque_date': self.cheque_date,
            'cheque_expiry_date': self.cheque_expiry_date,
        }

    @api.onchange('is_cheque_payment')
    def _onchange_is_cheque_payment(self):
        if not self.is_cheque_payment:
            self.cheque_number = False
            self.cheque_date = False
            self.cheque_expiry_date = False

    def _create_payment_vals_from_wizard(self, batch_result):
        payment_vals = super()._create_payment_vals_from_wizard(batch_result)
        payment_vals.update(self._get_cheque_payment_vals())
        return payment_vals

    def _create_payment_vals_from_batch(self, batch_result):
        payment_vals = super()._create_payment_vals_from_batch(batch_result)
        payment_vals.update(self._get_cheque_payment_vals())
        return payment_vals
