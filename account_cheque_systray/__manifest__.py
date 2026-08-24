{
    'name': "Advanced PDC & Cheque Management",
    'summary': """
        Manage Post-Dated Cheques with Intelligent Systray Notifications and Expiry Tracking.
    """,
    'description': """
        Elevate your accounting workflow with advanced Post-Dated Cheques (PDC) management.
        This module provides seamless tracking of cheque payments and integrates an intelligent
        systray notification system. Users are proactively alerted about pending and expiring
        cheques directly from the Odoo backend, ensuring zero missed deadlines.
        
        Key Features:
        - Integrated Cheque Fields in Payment Forms
        - Systray Notifications for Expiring Cheques
        - Color-coded Urgency Tracking (Overdue, Today, Future)
        - Direct One-Click Navigation to Cheque Records
    """,
    'author': "Rahmathullah K / Digitz Technologies",
    'website': "https://digitz.ae",
    'category': 'Accounting/Localizations',
    'version': '16.0.1.0.0',
    'depends': ['account'],
    'data': [
        'views/account_payment_register_views.xml',
        'views/account_payment_views.xml'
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
    'application': True,
    'auto_install': False,
    'license': 'OPL-1',
    'price': 0.00,
    'currency': 'USD',
}
