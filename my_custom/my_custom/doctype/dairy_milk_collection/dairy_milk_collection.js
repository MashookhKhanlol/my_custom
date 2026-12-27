frappe.ui.form.on("Dairy Milk Collection", {
  litres: calculate,
  fat_percentage: calculate
});

async function calculate(frm) {
  const rate_per_fat = await frappe.db.get_single_value("Milk Rate Settings", "rate_per_fat");
  const rate = flt(frm.doc.fat_percentage) * flt(rate_per_fat);

  frm.set_value("rate_per_litre", rate);
  frm.set_value("amount", flt(frm.doc.litres) * rate);

  if (flt(frm.doc.fat_percentage) > 8) frappe.msgprint("Fat looks too high, please check");
}

frappe.ui.form.on("Dairy Milk Collection", {
  refresh(frm) {
    if (frm.is_new() || frm.doc.purchase_receipt) return;

    frm.add_custom_button("Create Purchase Receipt", async () => {
      if (frm.is_dirty()) return frappe.msgprint("Save the entry first");

      const r = await frappe.call({
        method: "my_custom.my_custom.doctype.dairy_milk_collection.dairy_milk_collection.make_purchase_receipt",
        args: { name: frm.doc.name },
        freeze: true
      });
      frappe.set_route("Form", "Purchase Receipt", r.message);
    });
  }
});
