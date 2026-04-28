from pydantic import BaseModel

class Invoice(BaseModel):
    invoice_number: str
    seller: str
    buyer: str
    amount_ht: float
    vat_rate: float
