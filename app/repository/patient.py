from app.database.connection import engine
from sqlalchemy import text
from app.schemas.pat import requestpatient,requestpostpatient
from fastapi import HTTPException
from sqlalchemy.exc import DBAPIError

def getpatient():
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_get_all_patients""")
        )
        res=result.mappings().all()
    return res

def get_patient_by_id(patient_id:int):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_getbyid
                                @patient_id=:patient_id
                                """
                                ),
                                {
                                    "patient_id":patient_id
                                }
        )
        res=result.mappings().all()
    return res

def create_patient(new:requestpatient):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_createpatient
                                    @patient_name=:patient_name,
                                    @phone_number=:phone_number,
                                    @gender=:gender,
                                    @address=:address
                                """
                                ),
                                {

                                    "patient_name":new.patient_name,
                                    "phone_number":new.phone_number,
                                    "gender":new.gender,
                                    "address":new.address
                                }
        )
        row=result.fetchone()
        conn.commit()
        return {"message":"patient added successfully"}

def delete_pat(patient_id:int):
    try:
        with engine.connect() as conn:
            result=conn.execute(text("""exec sp_delete_patient
                                        @patient_id=:patient_id
                                    """
                                    ),
                                    {
                                        "patient_id":patient_id
                                    }
            )
            conn.commit()
            return {"message":"patient deleted successfully"}
    except DBAPIError as e:
        msg=str(e.orig).lower()
        if "50002" in str(e.orig):
            raise HTTPException(status_code=404, detail="Patient not found")
        raise

def reactivate_patient(patient_id):
    with engine.begin() as conn:
        result = conn.execute(
            text("""
                exec sp_reactivate_patient
                @patient_id=:patient_id
            """),
            {"patient_id": patient_id},
        )
        row = result.mappings().first()
        return dict(row) if row else None

def upd_pat(patient_id:int,new:requestpatient):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_update_patient
                                    @patient_id=:patient_id,
                                    @patient_name=:patient_name,
                                    @phone_number=:phone_number,
                                    @gender=:gender,
                                    @address=:address
                                """
                                ),
                                {
                                    "patient_id":patient_id,
                                    "patient_name":new.patient_name,
                                    "phone_number":new.phone_number,
                                    "gender":new.gender,
                                    "address":new.address
                                }
        )
        conn.commit()
        return {"message":"patient updated successfully"}

def search_pat(patient_id: int,patient_name: str,phone_number: str):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_search
                                    @patient_id=:patient_id,
                                    @patient_name=:patient_name,
                                    @phone_number=:phone_number
                                """
                                ),
                                {
                                    "patient_id":patient_id,
                                    "patient_name":patient_name,
                                    "phone_number":phone_number
                                })
        res=result.mappings().all()
    return res





def get_doctor_by_id(doctor_id:int):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_get_doctor_by_id
                                    @doctor_id=:doctor_id
                                """
                                ),
                                {
                                    "doctor_id":doctor_id
                                }
        )
        res=result.mappings().all()
    return res

