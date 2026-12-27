import frappe
from frappe.query_builder.functions import Sum

def execute(filters=None):
    columns = [
        {"fieldname": "farmer", "label": "Farmer", "fieldtype": "Link", "options": "Supplier", "width": 200},
        {"fieldname": "litres", "label": "Litres", "fieldtype": "Float", "width": 100},
        {"fieldname": "fat", "label": "Avg Fat", "fieldtype": "Float", "width": 100},
        {"fieldname": "snf", "label": "Avg SNF", "fieldtype": "Float", "width": 100},
        {"fieldname": "amount", "label": "Amount", "fieldtype": "Currency", "width": 140},
    ]
    Milk = frappe.qb.DocType("Dairy Milk Collection")
    query = (
        frappe.qb.from_(Milk)
        .select(
            Milk.farmer,
            Sum(Milk.litres).as_("litres"),
            (Sum(Milk.fat_percentage * Milk.litres) / Sum(Milk.litres)).as_("fat"),
            (Sum(Milk.snf * Milk.litres) / Sum(Milk.litres)).as_("snf"),
            Sum(Milk.amount).as_("amount"),
        )
        .where(Milk.date[filters.from_date:filters.to_date])
        .groupby(Milk.farmer)
    )
    if filters.farmer:
        query = query.where(Milk.farmer == filters.farmer)

    return columns, query.run(as_dict=True)
