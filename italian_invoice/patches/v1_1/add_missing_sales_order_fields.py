import frappe


def execute():
	"""
	Add missing Custom Fields to Sales Order for PA invoicing.

	Custom fields custom_cig and custom_codice_commessa are referenced
	in templates but were missing from Sales Order doctype.
	"""
	fields_to_add = [
		{
			"dt": "Sales Order",
			"fieldname": "custom_cig",
			"fieldtype": "Data",
			"label": "CIG (Codice Identificativo Gara)",
			"module": "Italian Invoice",
			"insert_after": "delivery_date",
		},
		{
			"dt": "Sales Order",
			"fieldname": "custom_codice_commessa",
			"fieldtype": "Data",
			"label": "Codice Commessa/Convenzione",
			"module": "Italian Invoice",
			"insert_after": "custom_cig",
		},
	]

	for field_data in fields_to_add:
		field_name = f"{field_data['dt']}-{field_data['fieldname']}"

		# Check if field already exists
		if frappe.db.exists("Custom Field", field_name):
			print(f"Field {field_name} already exists, skipping")
			continue

		try:
			# Create Custom Field document
			custom_field = frappe.get_doc({
				"doctype": "Custom Field",
				**field_data
			})
			custom_field.insert(ignore_permissions=True)
			print(f"Created field: {field_name}")
		except Exception as e:
			print(f"Error creating field {field_name}: {str(e)}")
			frappe.log_error(f"Error creating field {field_name}: {str(e)}", "Italian Invoice Patch Error")
