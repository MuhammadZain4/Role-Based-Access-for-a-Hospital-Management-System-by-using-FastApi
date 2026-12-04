from pydantic import BaseModel

class requestdoctor(BaseModel):
    user_id:int
    department_id:int
    docter_name:str 
    specialization:str
    phone:str


class requestdepartment(BaseModel):
    name:str
    description:str

class assigndoctor(BaseModel):
    doctor_id:int
    department_id:int

class request_store_doc_speci_and_avail(BaseModel):
    specialization:str
    availability:str