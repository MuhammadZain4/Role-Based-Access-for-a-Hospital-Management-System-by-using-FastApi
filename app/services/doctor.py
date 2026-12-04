from fastapi import APIRouter,HTTPException
from app.repository import doctor as d
from app.schemas.doc import requestdoctor,requestdepartment,assigndoctor,request_store_doc_speci_and_avail


def get_all_doctors():
    return d.get_all_doc()


def get_by_id(doctor_id:int):
    result=d.get_doctor_by_id(doctor_id)
    if not result:
        raise HTTPException(status_code=401,detail='doctor not found')
    return result

def add_doctor_detail(new:requestdoctor):
    return d.create_doctor(new)

def update_doctor(doctor_id:int,new:requestdoctor):
    result=d.upd_doc(doctor_id,new)
    if result is None:
        raise HTTPException(status_code=401,detail="doctor not found")
    return result

def create_department(new:requestdepartment):
    result=d.create_dept(new)
    return result

def get_dept_by_id(department_id:int):
    result=d.get_department_by_id(department_id)
    if not result:
        raise HTTPException(status_code=404,detail="department not found")
    return result

def get_all_dept():
    result=d.get_all_department()
    return result

def update_department(department_id:int,new:requestdepartment):
    result=d.get_department_by_id(department_id)
    if not result:
        raise HTTPException(status_code=404,detail="invalid department")
    return d.upd_dept(department_id,new)

def delete_department(department_id:int):
    result=d.get_department_by_id(department_id)
    if not result:
            raise HTTPException(status_code=401,detail="invalid department")
    return d.del_dept(department_id)

def assign_dept_to_doctor(new: assigndoctor):
    dept = d.get_department_by_id(new.department_id)     # sirf number
    if dept is None:
        raise HTTPException(status_code=404, detail="Invalid department id")

    doctor = d.get_doctor_by_id(new.doctor_id)           # doctor ke liye bhi wahi
    if doctor is None:
        raise HTTPException(status_code=404, detail="Invalid doctor id")

    return d.assign_dept_to_doc(new)

def storedocavail(doctor_id:int):
    result=d.get_doc_spec_and_avai(doctor_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Invalid doctor id")
    return result

def retriev_doctor_by_department_and_specialization(department_id:int,specialization:str):
    result=d.get_deoctor_by_dept_or_spec(department_id,specialization)
    if result is None:
        raise HTTPException(status_code=404, detail="Please give a correct detail")
    return result


