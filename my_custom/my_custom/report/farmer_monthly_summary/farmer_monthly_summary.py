import frappe
from frappe.query_builder.functions import Sum

def execute(filters=None):
    columns = [
        {"fieldname": "farmer", "label": "Farmer", "fieldtype": "Link", "options": "Supplier", "width": 200},
        {"fieldname": "litres", "label": "Litres", "fieldtype": "Float", "width": 120},
        {"fieldname": "amount", "label": "Amount", "fieldtype": "Currency", "width": 150},
    ]
    Milk = frappe.qb.DocType("Dairy Milk Collection")
    data = (
        frappe.qb.from_(Milk)
        .select(Milk.farmer, Sum(Milk.litres).as_("litres"), Sum(Milk.amount).as_("amount"))
        .where(Milk.date[filters.from_date:filters.to_date])
        .groupby(Milk.farmer)
    ).run(as_dict=True)
    return columns, data
