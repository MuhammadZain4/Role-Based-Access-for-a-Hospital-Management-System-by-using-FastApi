from fastapi import HTTPException
from app.repository import availability as repo


def add_availability(data):
    return repo.add_availability(data)


def get_all_availability():
    return repo.get_all_availability()


def get_doctor_availability(doctor_id: int):
    return repo.get_doctor_availability(doctor_id)     


def update_availability(availability_id: int, data):
    result = repo.update_availability(availability_id, data)
    if result is None:
        raise HTTPException(status_code=404, detail="Invalid availability id")
    return result


def delete_availability(availability_id: int):
    if not repo.delete_availability(availability_id):
        raise HTTPException(status_code=404, detail="Invalid availability id")
    return {"availability_id": availability_id}