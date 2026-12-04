from pydantic import BaseModel
from datetime import date
class requestmedicine(BaseModel):
    name:str
    unit_price:float


class MedicineCreate(BaseModel):
    name: str
    unit_price: float
    quantity: int       
    expiry_date: date


from typing import Literal
class RequestStockMovement(BaseModel):
    inventory_id: int
    transaction_type: Literal["Addition", "Deduction"]
    quantity: int
    reason: str | None = None
    performed_by: int