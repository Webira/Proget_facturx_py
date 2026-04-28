from fastapi import FastAPI
from models import Invoice
from services.facturx_service import generate_facturx_file

app = FastAPI()

@app.post("/generate-invoice")
def generate_invoice(invoice: Invoice):
    """
    Endpoint principal :
    - reçoit données JSON
    - génère facture Factur-X
    """
    file_path = generate_facturx_file(invoice)
    return {"file": file_path}
