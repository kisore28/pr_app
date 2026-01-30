import frappe
from frappe.model.document import Document


class PurchaseRequest(Document):

    def validate(self):
        self.set_high_value()

    def before_submit(self):
        self.amount_cal()

    def set_high_value(self):
        total = self.total_amount or 0
        self.high_value = 1 if total > 50000 else 0
        
    def amount_cal(self):
        if not self.items:
            frappe.throw("Items table cannot be empty before submitting.")
        if self.items:
            for row in self.items:
                qty_missing = not row.quantity
                rate_missing = not row.rate
                
            if qty_missing and rate_missing:
                frappe.throw(
                    f"Row {row.idx}: Quantity and Rate must be set before submitting."
                )
            if not row.item_code:
                frappe.throw(
                    f"Row {row.idx}: Item must be set before submitting."
                )

            if qty_missing:
                frappe.throw(
                    f"Row {row.idx}: Quantity must be set before submitting."
                )
            
            if rate_missing:
                frappe.throw(
                    f"Row {row.idx}: Rate must be set before submitting."
                )