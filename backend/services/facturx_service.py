from facturx import generate_facturx
from services.xml_service import generate_xml
from services.pdf_service import generate_pdf

def generate_facturx_file(invoice):
    """
    Fusion PDF + XML = Factur-X
    """
    xml = generate_xml(invoice)
    pdf = generate_pdf(invoice)

    output = "facturx_invoice.pdf"

    generate_facturx(pdf, xml, output)

    return output
