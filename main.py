import fpdf

class Invoice:
    def __init__(self, client_name, client_address, invoice_date, invoice_number, total_amount):
        self.client_name = client_name
        self.client_address = client_address
        self.invoice_date = invoice_date
        self.invoice_number = invoice_number
        self.total_amount = total_amount

    def generate_pdf(self):
        pdf = fpdf.FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=15)
        pdf.cell(200, 10, txt="Invoice", ln=True, align='C')
        pdf.ln(10)
        pdf.set_font("Arial", size=12)
        pdf.cell(200, 10, txt=f"Invoice Number: {self.invoice_number}", ln=True, align='L')
        pdf.cell(200, 10, txt=f"Invoice Date: {self.invoice_date}", ln=True, align='L')
        pdf.cell(200, 10, txt=f"Client Name: {self.client_name}", ln=True, align='L')
        pdf.cell(200, 10, txt=f"Client Address: {self.client_address}", ln=True, align='L')
        pdf.ln(10)
        pdf.set_font("Arial", size=15)
        pdf.cell(200, 10, txt="Invoice Details", ln=True, align='C')
        pdf.ln(10)
        pdf.set_font("Arial", size=12)
        pdf.cell(200, 10, txt="Subtotal:", ln=True, align='L')
        pdf.cell(200, 10, txt="Tax (10%):", ln=True, align='L')
        pdf.cell(200, 10, txt="Total:", ln=True, align='L')
        pdf.ln(10)
        pdf.set_font("Arial", size=15)
        pdf.cell(200, 10, txt=f"Subtotal: {self.total_amount * 0.9}", ln=True, align='L')
        pdf.cell(200, 10, txt=f"Tax (10%): {self.total_amount * 0.1}", ln=True, align='L')
        pdf.cell(200, 10, txt=f"Total: {self.total_amount}", ln=True, align='L')
        pdf.output("invoice.pdf")
```

```python
invoice = Invoice("John Doe", "123 Main St", "2024-03-01", "INV001", 100)
invoice.generate_pdf()
