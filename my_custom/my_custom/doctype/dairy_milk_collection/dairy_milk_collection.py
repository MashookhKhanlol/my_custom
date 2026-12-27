import frappe
from frappe.model.document import Document
from frappe.utils import flt

class DairyMilkCollection(Document):
    def validate(self):
        if flt(self.litres) <= 0:
            frappe.throw("Litres must be more than 0")
        if flt(self.fat_percentage) <= 0:
            frappe.throw("Fat Percentage must be more than 0")

        duplicate = frappe.db.exists("Dairy Milk Collection", {
            "farmer": self.farmer,
            "date": self.date,
            "shift": self.shift,
            "name": ("!=", self.name),
        })
        if duplicate:
            frappe.throw(f"Entry {duplicate} already exists for this farmer, date and shift")

        rate_per_fat = flt(frappe.db.get_single_value("Milk Rate Settings", "rate_per_fat"))
        self.rate_per_litre = flt(self.fat_percentage) * rate_per_fat
        self.amount = flt(self.litres) * self.rate_per_litre


@frappe.whitelist(methods=["POST"])
def make_purchase_receipt(name):
    entry = frappe.get_doc("Dairy Milk Collection", name, for_update=True)
    entry.check_permission("write")

    if entry.purchase_receipt:
        frappe.throw(f"Receipt {entry.purchase_receipt} already exists")

    warehouse = frappe.db.get_value(
        "Warehouse", {"warehouse_name": "Main Store", "is_group": 0}, ["name", "company"], as_dict=True
    )
    if not warehouse:
        frappe.throw("Create a warehouse named Main Store first")

    receipt = frappe.get_doc({
        "doctype": "Purchase Receipt",
        "supplier": entry.farmer,
        "company": warehouse.company,
        "items": [{
            "item_code": "MILK",
            "qty": entry.litres,
            "rate": entry.rate_per_litre,
            "warehouse": warehouse.name,
        }],
    }).insert()

    entry.db_set("purchase_receipt", receipt.name)
    return receipt.name


@frappe.whitelist(methods=["POST"])
def make_purchase_receipt(name):
    entry = frappe.get_doc("Dairy Milk Collection", name, for_update=True)
    entry.check_permission("write")

    if entry.purchase_receipt:
        frappe.throw(f"Receipt {entry.purchase_receipt} already exists")

    warehouse = frappe.db.get_value(
        "Warehouse", {"warehouse_name": "Main Store", "is_group": 0}, ["name", "company"], as_dict=True
    )
    if not warehouse:
        frappe.throw("Create a warehouse named Main Store first")

    receipt = frappe.get_doc({
        "doctype": "Purchase Receipt",
        "supplier": entry.farmer,
        "company": warehouse.company,
        "items": [{
            "item_code": "MILK",
            "qty": entry.litres,
            "rate": entry.rate_per_litre,
            "warehouse": warehouse.name,
        }],
    }).insert()

    entry.db_set("purchase_receipt", receipt.name)
    return receipt.name
