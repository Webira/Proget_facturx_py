from lxml import etree

def generate_xml(invoice):
    """
    Génère XML conforme EN16931 simplifié
    """
    root = etree.Element("Invoice")

    etree.SubElement(root, "ID").text = invoice.invoice_number
    etree.SubElement(root, "Seller").text = invoice.seller
    etree.SubElement(root, "Buyer").text = invoice.buyer

    total_ttc = invoice.amount_ht * (1 + invoice.vat_rate)

    etree.SubElement(root, "TotalHT").text = str(invoice.amount_ht)
    etree.SubElement(root, "TotalTTC").text = str(total_ttc)

    tree = etree.ElementTree(root)
    tree.write("invoice.xml", pretty_print=True)

    return "invoice.xml"
