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
