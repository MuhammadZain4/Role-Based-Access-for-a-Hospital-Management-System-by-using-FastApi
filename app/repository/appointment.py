from app.database.connection import engine
from sqlalchemy import text
from app.schemas.appoint import requestappoint,request_res_cancel_appoint
from sqlalchemy.exc import DBAPIError
from fastapi import HTTPException
from datetime import date
import re


def gat_all_appoint():
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_get_all_appointments"""))
        res=result.mappings().all()
    return res

def book_appoint(new):
    try:
        with engine.begin() as conn:
            result = conn.execute(
                text("""exec sp_book_appointment
                        @patient_id=:patient_id, @doctor_id=:doctor_id,
                        @appointment=:appointment, @appointment_time=:appointment_time"""),
                {"patient_id": new.patient_id, "doctor_id": new.doctor_id,
                 "appointment": new.appointment, "appointment_time": new.appointment_time},
            )
            row = result.mappings().fetchone()
            return dict(row) if row else None
    except DBAPIError as e:
        raw = str(e.orig)                                           # str(e) nahi, e.orig
        m = re.search(r"\[SQL Server\](.*?) \(\d+\)", raw, re.S)    # sirf aakhri " (50004)" hataya
        text_ = (m.group(1) if m else raw).strip()
        msg = text_.lower()

        if "patient not found" in msg:
            raise HTTPException(status_code=404, detail="Invalid patient id")
        if "doctor not found" in msg:
            raise HTTPException(status_code=404, detail="Invalid doctor id")
        if "must be in the future" in msg:
            raise HTTPException(status_code=400, detail="Appointment time must be in the future")
        if "not available" in msg or "already has an appointment" in msg:
            raise HTTPException(status_code=409, detail=text_[:1].upper() + text_[1:])
        raise

def get_appoint_by_id(appointment_id:int):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_get_appointment_by_id
                                    @appointment_id=:appointment_id
                                """
                                ),
                                {
                                    "appointment_id":appointment_id
                                }
        )
        res=result.mappings().all()
    return res

def retrieve_appoint(patient_id:int,doctor_id:int,appointment:date,status:str):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_retreive_appointment
                                    @patient_id=:patient_id,
                                    @doctor_id=:doctor_id,
                                    @appointment=:appointment,
                                    @status=:status
                                """
                                ),
                                {
                                    "patient_id":patient_id,
                                    "doctor_id":doctor_id,
                                    "appointment":appointment,
                                    "status":status
                                }
        )
        res=result.mappings().fetchall()
    return res

def reschedule_cancel_appoint(appointment_id:int,new:request_res_cancel_appoint):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_reshedule_cancel_appointments
                                    @appointment_id=:appointment_id,
                                    @appointment=:appointment,
                                    @status=:status
                                """),
                                {
                                    "appointment_id":appointment_id,
                                    "appointment":new.appointment,
                                    "status":new.status
                                }
        )
        conn.commit()
        return{"message":"query executed successfully"}
        