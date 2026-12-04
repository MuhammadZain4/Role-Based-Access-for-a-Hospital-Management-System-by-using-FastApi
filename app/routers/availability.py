from fastapi import APIRouter, Path,Depends
from app.dependencies.auth import require_roles
from app.schemas.availability import RequestAvailability, UpdateAvailability
from app.services import availability as s

router = APIRouter(
    prefix="/availability",
    tags=["Doctor Availability"],
    dependencies=[Depends(require_roles('receptionist', 'doctor'))],
)


@router.post("/", dependencies=[Depends(require_roles())])
def add_availability(data: RequestAvailability):
    created = s.add_availability(data)
    return {"message": "Availability added successfully", "availability": created}


@router.get("/")
def get_all_availability():
    return s.get_all_availability()


@router.get("/doctor/{doctor_id}")
def get_doctor_availability(doctor_id: int = Path(..., gt=0)):
    return s.get_doctor_availability(doctor_id)


@router.put("/{availability_id}",dependencies=[Depends(require_roles())])
def update_availability(data: UpdateAvailability, availability_id: int = Path(..., gt=0)):
    updated = s.update_availability(availability_id, data)
    return {"message": "Availability updated successfully", "availability": updated}


@router.delete("/{availability_id}",dependencies=[Depends(require_roles())])
def delete_availability(availability_id: int = Path(..., gt=0)):
    return {"message": "Availability deleted successfully", **s.delete_availability(availability_id)}