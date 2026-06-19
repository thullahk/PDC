# Post-Dated Cheques (PDC) Management

**Track post-dated cheque payments with real-time systray notifications in Odoo 16.**

[![License: LGPL-3](https://img.shields.io/badge/License-LGPL--3-blue.svg)](https://www.gnu.org/licenses/lgpl-3.0)
[![Odoo Version](https://img.shields.io/badge/Odoo-16.0-875A7B.svg)](https://www.odoo.com)

---

## Overview

This module extends Odoo 16's Accounting module to support **post-dated cheque (PDC)** management. It adds cheque tracking fields to customer payments, integrates with the invoice payment registration wizard, and provides a **real-time systray notification widget** so you never miss an expiring cheque.

## Features

### 📝 Cheque Details on Payments
- Toggle **"Pay by Cheque"** on any inbound customer payment
- Record **Cheque Number**, **Origin Date**, **Expiry Date**, and **Bank Name**
- Bank name auto-populates from the selected payment journal
- All fields support Odoo's built-in chatter tracking

### ⚡ Register Payment Wizard Integration
- Capture cheque details directly from the **"Register Payment"** wizard on invoices
- Cheque data seamlessly carries over to the created `account.payment` record
- Batch payment validation ensures one cheque isn't split across multiple payments

### 🔔 Systray Notification Widget
- Live **notification bell** in the Odoo toolbar
- Shows a **badge count** of all pending cheques
- Dropdown displays cheques sorted by urgency with color-coded status:
  - 🟢 **OK** — More than 3 days until expiry
  - 🟡 **Warning** — 3 days or less until expiry
  - 🔴 **Overdue** — Past the expiry date
- **One-click navigation** to the payment record

### 🛡️ Validation & Safety
- Cheque expiry date is mandatory when "Pay by Cheque" is enabled
- Prevents registering a single cheque across multiple ungrouped payments
- Respects `account.group_account_invoice` security group

## Technical Details

| Attribute      | Value                          |
|----------------|--------------------------------|
| **Module**     | `account_cheque_systray`       |
| **Version**    | `16.0.1.0.0`                   |
| **Depends**    | `account`                      |
| **License**    | LGPL-3                         |
| **Models**     | `account.payment`, `account.payment.register` |
| **JS Framework** | OWL (Odoo Web Library)       |

## Installation

1. Clone or download this repository into your Odoo addons directory.
2. Update the module list: **Settings → Apps → Update Apps List**.
3. Search for **"Post-Dated Cheques"** and click **Install**.

## Configuration

No additional configuration is required. The module works out of the box with the standard Accounting/Invoicing module.

## Screenshots

### Payment Form
![Payment Form](static/description/payment_form_screenshot.png)

### Systray Notifications
![Systray Widget](static/description/systray_screenshot.png)

### Register Payment Wizard
![Register Payment](static/description/register_payment_screenshot.png)

## Support

- **Email:** [support@digitztechnologies.com](mailto:support@digitztechnologies.com)
- **Website:** [digitztechnologies.com](https://www.digitztechnologies.com)

## License

This module is licensed under the [LGPL-3](https://www.gnu.org/licenses/lgpl-3.0.en.html) license.

---

**Developed by [Digitz Technologies](https://www.digitztechnologies.com)**
