// Copyright (c) 2026, Kisore and contributors
// For license information, please see license.txt

frappe.ui.form.on("Purchase Request", {
	refresh(frm) {
        make_fields_read_only(frm)
        get_user_id(frm)
	},
});

frappe.ui.form.on("Purchase Request Item", {
	quantity:function(frm,cdt,cdn) {
        calculate_amount(frm,cdt,cdn)
	},
    rate:function(frm,cdt,cdn) {
        calculate_amount(frm,cdt,cdn)
	},
    items_remove:function(frm){
    calculate_total_amount(frm)
    }
});

function calculate_amount(frm,cdt,cdn){
    let row=locals[cdt][cdn]
    row.amount=row.quantity*row.rate
    calculate_total_amount(frm)
}
function calculate_total_amount(frm){
    let total_amount=0

    frm.doc.items.forEach(element => {
        total_amount+=element.amount
    });
    frm.set_value("total_amount",total_amount)
}

function make_fields_read_only(frm) {
    const requested_by_emp = frm.doc.requested_by;
    if (!requested_by_emp) return;

    frappe.db.get_value("Employee", requested_by_emp, "user_id")
        .then(r => {
            const requested_by_user = r.message?.user_id;
            // console.log(requested_by_user)
            if (frappe.session.user !== requested_by_user) {
                Object.keys(frm.fields_dict).forEach(fieldname => {
                    frm.set_df_property(fieldname, "read_only", 1);
                });
            }
            else if (
                frappe.session.user === requested_by_user &&
                !["Draft", "Rejected"].includes(frm.doc.workflow_state)
            ) {
                Object.keys(frm.fields_dict).forEach(fieldname => {
                    frm.set_df_property(fieldname, "read_only", 1);
                });
            }
        });
}


function get_user_id(frm){
    if (frm.is_new()) {
            frappe.call({
                method: "frappe.client.get_value",
                args: {
                    doctype: "Employee",
                    filters: { "user_id": frappe.session.user },
                    fieldname: ["name", "employee_name"]
                },
                callback: function(r) {
                    if (r.message) {
                        frm.set_value("requested_by", r.message.name);
                    }
                }
            });
            
        }
}