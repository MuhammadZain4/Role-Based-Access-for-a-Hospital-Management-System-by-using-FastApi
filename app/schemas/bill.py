from pydantic import BaseModel
from datetime import datetime
from typing import Optional
class requestinvoice(BaseModel):
    patient_id:int
    total_amount:float
    status:str
    created_at:datetime

class requestothercharges(BaseModel):
    bill_id:int
    description:str
    charge_type:str
    amount:float

class requestedinvoiceid_patientid(BaseModel):
    invoice_id:int
    patient_id:int
    total_amount:float
    status:str
    created_at:datetime


from typing import Literal

class PayBill(BaseModel):
    payment_method: Literal["Cash", "Card"]


class InvoiceUpdateSchema(BaseModel):
    patient_id: int
    total_amount: float
    status: str
    created_at: datetime
    payment_method: Optional[str] = None
    paid_at: Optional[datetime] = None
