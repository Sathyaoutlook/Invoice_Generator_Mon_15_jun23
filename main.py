print('9.This is the Invoice Generator')


from fpdf import FPDF
import os

def get_invoice_data():
    print("=== Invoice Generator ===\n")
    invoice = {}
    invoice["client"] = input("Client Name: ")
    invoice["invoice_no"] = input("Invoice Number: ")
    invoice["date"] = input("Date (YYYY-MM-DD): ")
    invoice["items"] = []

    while True:
        desc = input("Item Description: ")
        qty = int(input("Quantity: "))
        price = float(input("Unit Price (Rs.): "))
        invoice["items"].append({"desc": desc, "qty": qty, "price": price})

        more = input("Add another item? (y/n): ").lower()
        if more != "y":
            break

    return invoice

def generate_pdf(invoice):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="INVOICE", ln=True, align="C")
    pdf.ln(10)

    pdf.cell(100, 10, txt=f"Client: {invoice['client']}", ln=True)
    pdf.cell(100, 10, txt=f"Invoice No: {invoice['invoice_no']}", ln=True)
    pdf.cell(100, 10, txt=f"Date: {invoice['date']}", ln=True)
    pdf.ln(10)

    pdf.set_font("Arial", "B", 12)
    pdf.cell(80, 10, "Description", border=1)
    pdf.cell(30, 10, "Qty", border=1)
    pdf.cell(40, 10, "Unit Price", border=1)
    pdf.cell(40, 10, "Total", border=1, ln=True)
    pdf.set_font("Arial", size=12)

    grand_total = 0
    for item in invoice["items"]:
        total = item["qty"] * item["price"]
        grand_total += total
        pdf.cell(80, 10, item["desc"], border=1)
        pdf.cell(30, 10, str(item["qty"]), border=1)
        pdf.cell(40, 10, f"Rs.{item['price']:.2f}", border=1)
        pdf.cell(40, 10, f"Rs.{total:.2f}", border=1, ln=True)

    pdf.ln(5)
    pdf.set_font("Arial", "B", 12)
    pdf.cell(150, 10, "Grand Total:", border=0)
    pdf.cell(40, 10, f"Rs.{grand_total:.2f}", border=1)

    filename = f"Invoice_{invoice['invoice_no']}.pdf"
    pdf.output(filename)
    print(f"\n✅ Invoice saved as '{filename}' in: {os.getcwd()}")

if __name__ == "__main__":
    invoice_data = get_invoice_data()
    generate_pdf(invoice_data)

