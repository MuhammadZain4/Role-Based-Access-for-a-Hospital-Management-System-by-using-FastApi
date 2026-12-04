from fastapi import APIRouter,HTTPException
from app.repository import patient as pt
from app.schemas.pat import requestpatient,requestpostpatient
import logging
logger=logging.getLogger(__name__)
from sqlalchemy.exc import DBAPIError


def get_patients():
    return pt.getpatient()

def getById(patient_id:int):
    result=pt.get_patient_by_id(patient_id)
    if not result:
        raise HTTPException(status_code=401,detail='patient not found')
    return result

def create_new(new:requestpatient):
    result=pt.create_patient(new)
    return result

def delete_patient(patient_id:int):
    result=pt.delete_pat(patient_id)
    if not result:
        raise HTTPException(status_code=401,detail='patient not found')
    return result

def reactivate_patient(patient_id):
    try:
        patient = pt.reactivate_patient(patient_id)
    except DBAPIError as e:
        msg = str(e.orig)
        if "50002" in msg:
            raise HTTPException(status_code=404, detail="Patient not found")
        if "50004" in msg:
            raise HTTPException(status_code=409, detail="Patient is already active")
        logger.exception("reactivate patient failed")
        raise
    logger.info("patient reactivated patient_id=%s", patient_id)
    return patient

def update_patient(patient_id:int,new:requestpatient):
    result=pt.upd_pat(patient_id,new)
    if not result:
        raise HTTPException(status_code=401,detail='patient not found')
    return result

def search_patient(patient_id:int,patient_name:str,phone_number:str):
    result=pt.search_pat(patient_id,patient_name,phone_number)
    if not result:
        raise HTTPException(status_code=401,detail='at least required one field')
    return result


