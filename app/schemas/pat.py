from pydantic import BaseModel

class requestpatient(BaseModel):
    patient_name:str
    phone_number:str
    gender:str
    address:str


class requestpostpatient(BaseModel):
    patient_id:int
    patient_name:str
    phone_number:str
    gender:str
    address:str

class requested_user(BaseModel):
    user_name:str
    email:str
    hashed_password:str
