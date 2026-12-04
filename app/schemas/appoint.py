from pydantic import BaseModel
from datetime import date
from datetime import date, time
class requestappoint(BaseModel):
    patient_id:int
    doctor_id:int
    appointment:date
    appointment_time: time

class request_res_cancel_appoint(BaseModel):
    appointment:date
    status:str


