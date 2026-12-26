import frappe

def update_receipts(invoice, method=None):
    receipts = {row.purchase_receipt for row in invoice.items if row.purchase_receipt}
    for name in receipts:
        done = frappe.db.exists(
            "Purchase Invoice Item", {"purchase_receipt": name, "docstatus": 1}
        )
        frappe.db.set_value(
            "Purchase Receipt", name, "custom_purchase_invoice_done", 1 if done else 0
        )
