from fpdf import FPDF

pdf = FPDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.set_font("Arial", size=12)

with open("contract_complex.txt", "r") as f:
    for line in f:
        pdf.cell(0, 10, line.strip(), ln=True)

pdf.output("invoice_simple.pdf")