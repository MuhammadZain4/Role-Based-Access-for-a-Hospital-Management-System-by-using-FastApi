from fastapi import APIRouter,HTTPException
from app.repository import appointment as a
from app.schemas.appoint import requestappoint,request_res_cancel_appoint
from datetime import date

def get_all():
    return a.gat_all_appoint()

def get_appointment(appointment_id:int):
    return a.get_appoint_by_id(appointment_id)

def book_appointment(new:requestappoint):
    return a.book_appoint(new)

def retreive_appoint_details(patient_id:int,doctor_id:int,appointment:date,status:str):
    result=a.retrieve_appoint(patient_id,doctor_id,appointment,status)
    if result is None:
        raise HTTPException(status_code=401,details='invalid details')
    return result

def rescedule_cancel_appointment(appointment_id:int,new:request_res_cancel_appoint):
    return a.reschedule_cancel_appoint(appointment_id,new)