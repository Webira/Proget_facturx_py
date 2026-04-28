from reportlab.pdfgen import canvas

def generate_pdf(invoice):
    """
    Génère PDF lisible (partie humaine Factur-X)
    """
    file_name = "invoice.pdf"
    c = canvas.Canvas(file_name)

    c.drawString(100, 750, f"Facture : {invoice.invoice_number}")
    c.drawString(100, 700, f"Client : {invoice.buyer}")
    c.drawString(100, 650, f"Total HT : {invoice.amount_ht} €")

    total = invoice.amount_ht * (1 + invoice.vat_rate)
    c.drawString(100, 600, f"Total TTC : {total} €")

    c.save()

    return file_name
