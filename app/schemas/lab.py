from pydantic import BaseModel
from datetime import datetime
class requested_lab_test(BaseModel):
    patient_id:int
    doctor_id:int
    test_id:int
    name:str

class LabOrderUpdateSchema(BaseModel):
    patient_id: int
    doctor_id: int
    test_id: int
    status: str
    ordered_at: datetime