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
