from fastapi import HTTPException
from sqlalchemy import text
from sqlalchemy.exc import DBAPIError

from app.database.connection import engine


def _raise(e: DBAPIError):
    """SQL ke errors ko clean HTTP errors mein badalta hai."""
    msg = str(e.orig).lower()
    if "doctor not found" in msg:
        raise HTTPException(status_code=404, detail="Invalid doctor id")
    if "not found" in msg:
        raise HTTPException(status_code=404, detail="Invalid availability id")
    if "overlaps" in msg:
        raise HTTPException(status_code=409, detail="This slot overlaps an existing availability of the doctor")
    if "reference constraint" in msg:
        raise HTTPException(status_code=409, detail="Appointments are linked to this slot, so it cannot be deleted")
    if "foreign key" in msg:
        raise HTTPException(status_code=400, detail="Invalid doctor id")
    if "check constraint" in msg:
        raise HTTPException(status_code=400, detail="Working hours must be between 17:00 and 22:00 and start time must be before end time")
    raise e


# ADD AVAILABILITY
def add_availability(data):
    try:
        with engine.begin() as conn:
            result = conn.execute(
                text("""
                    EXEC sp_AddDocAvailability
                        @doctor_id = :doctor_id,
                        @available_day = :available_day,
                        @room_no = :room_no,
                        @start_time = :start_time,
                        @end_time = :end_time
                """),
                {
                    "doctor_id": data.doctor_id,
                    "available_day": data.available_day,
                    "room_no": data.room_no,
                    "start_time": data.start_time,
                    "end_time": data.end_time,
                },
            )
            res = result.mappings().first()
            return dict(res) if res else None
    except DBAPIError as e:
        _raise(e)


# GET ALL AVAILABILITY
def get_all_availability():
    with engine.connect() as conn:
        result = conn.execute(text("EXEC sp_GetAllDocAvailabili"))      # naam check karo
        return [dict(row) for row in result.mappings().all()]


# GET AVAILABILITY BY DOCTOR ID (saari rows, doctor na mile to 404)
def get_doctor_availability(doctor_id: int):
    try:
        with engine.connect() as conn:
            result = conn.execute(
                text("EXEC sp_get_doctor_availability @doctor_id = :doctor_id"),
                {"doctor_id": doctor_id},
            )
            return [dict(row) for row in result.mappings().all()]
    except DBAPIError as e:
        _raise(e)


# UPDATE AVAILABILITY
def update_availability(availability_id: int, data):
    try:
        with engine.begin() as conn:
            result = conn.execute(
                text("""
                    EXEC sp_UpdateDocAvailability
                        @availability_id = :availability_id,
                        @available_day = :available_day,
                        @room_no = :room_no,
                        @start_time = :start_time,
                        @end_time = :end_time
                """),
                {
                    "availability_id": availability_id,
                    "available_day": data.available_day,
                    "room_no": data.room_no,
                    "start_time": data.start_time,
                    "end_time": data.end_time,
                },
            )
            res = result.mappings().first()
            return dict(res) if res else None          # None -> service 404
    except DBAPIError as e:
        _raise(e)


# DELETE AVAILABILITY
def delete_availability(availability_id: int):
    try:
        with engine.begin() as conn:
            result = conn.execute(
                text("EXEC sp_DeleteDocAvailability @availability_id = :availability_id"),
                {"availability_id": availability_id},
            )
            res = result.mappings().first()
            return res["affected_rows"] > 0 if res else False      # False -> service 404
    except DBAPIError as e:
        _raise(e)