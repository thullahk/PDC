/** @odoo-module */

import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { Component, useState, onWillStart } from "@odoo/owl";
import { Dropdown } from "@web/core/dropdown/dropdown";
import { DropdownItem } from "@web/core/dropdown/dropdown_item";

export class ChequeSystray extends Component {
    static template = "account_cheque_systray.ChequeSystray";
    static components = { Dropdown, DropdownItem };
    static props = { "*": true };

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");

        this.state = useState({
            cheques: [],
            isVisible: false,
        });

        onWillStart(async () => {
            try {
                const hasAccess = await this.orm.call("account.payment", "check_cheque_systray_access", [])
                    .catch(() => false);

                this.state.isVisible = hasAccess;

                if (hasAccess) {
                    let data = await this.orm.call("account.payment", "get_cheque_dashboard_data", [])
                        .catch(() => []);

                    data.sort((a, b) => {
                        if (a.days < 0 && b.days >= 0) {
                            return 1;
                        }
                        if (a.days >= 0 && b.days < 0) {
                            return -1;
                        }
                        return a.days - b.days;
                    });
                    this.state.cheques = data;
                }
            } catch (e) {
                console.error("ChequeSystray error:", e);
                this.state.isVisible = false;
            }
        });
    }

    openPayment(paymentId) {
        this.action.doAction({
            type: 'ir.actions.act_window',
            res_model: 'account.payment',
            res_id: paymentId,
            views: [[false, 'form']],
            target: 'current',
        });
    }
}

export const systrayItem = {
    Component: ChequeSystray,
};

registry.category("systray").add("account_cheque_systray.ChequeSystray", systrayItem, { sequence: 100 });
