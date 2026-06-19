{
    'name': "Post-Dated Cheques (PDC) Management",
    'summary': "Track post-dated cheque payments with systray notifications for expiring and overdue cheques.",
    'description': """
Post-Dated Cheques (PDC) Management for Odoo 16
=================================================

Effortlessly manage post-dated cheque (PDC) payments directly within Odoo's
Accounting module. This app adds cheque tracking fields to customer payments,
integrates with the invoice payment registration wizard, and provides a
real-time systray notification widget so you never miss an expiring cheque.

Key Features
------------
* **Cheque Details on Payments** – Record cheque number, origin date, expiry
  date, and bank name on every inbound customer payment.
* **Register Payment Wizard** – Capture cheque details when registering
  payments directly from customer invoices.
* **Systray Notifications** – A live notification bell in the Odoo top bar
  shows all pending cheques sorted by urgency with color-coded badges
  (green = OK, orange = expiring soon, red = overdue).
* **One-Click Navigation** – Click any cheque in the systray dropdown to
  jump straight to the payment record.
* **Validation & Safety** – Enforces mandatory expiry dates and prevents
  assigning a single cheque to multiple ungrouped payments.
* **Full Tracking** – All cheque fields support Odoo's built-in chatter
  tracking for complete audit trails.

Technical Details
-----------------
* Extends ``account.payment`` and ``account.payment.register`` models.
* OWL-based systray component using Odoo 16 web framework.
* Respects ``account.group_account_invoice`` security group.
* Lightweight – depends only on the ``account`` module.
    """,
    'author': "Digitz Technologies",
    'website': "https://www.digitztechnologies.com",
    'support': "support@digitztechnologies.com",
    'category': 'Accounting/Payment',
    'version': '16.0.1.0.0',
    'depends': ['account'],
    'data': [
        'views/account_payment_register_views.xml',
        'views/account_payment_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'account_cheque_systray/static/src/js/cheque_systray.js',
            'account_cheque_systray/static/src/xml/cheque_systray.xml',
        ],
    },
    'images': [
        'static/description/banner.png',
        'static/description/how_it_works.png',
        'static/description/cheque_fields_feature.png',
        'static/description/systray_feature.png',
        'static/description/register_feature.png',
        'static/description/validation_safety.png',
        'static/description/technical_specs.png',
    ],
    'installable': True,
    'auto_install': False,
    'application': False,
    'license': 'LGPL-3',
    'price': 0.00,
    'currency': 'USD',
}
