from fastapi import APIRouter,Depends
from app.services import patient as p
from app.schemas.pat import requestpatient,requestpostpatient
from app.dependencies.auth import require_roles
router=APIRouter(
    prefix='/pateint',
    tags=['Patient details'],
    dependencies=[Depends(require_roles("receptionist", "doctor"))],
)

@router.get('/patient')
def GET_ALL_Patient():
    return p.get_patients()

@router.get('/')
def getPatientByID(patient_id:int):
    return p.getById(patient_id)

@router.post('/',dependencies=[Depends(require_roles("receptionist"))])
def register_new_patient(new:requestpatient):
    return p.create_new(new)

@router.delete('/',dependencies=[Depends(require_roles())])
def Delete_Pateint(patient_id:int):
    return p.delete_patient(patient_id)

@router.patch("/{patient_id}/reactivate",dependencies=[Depends(require_roles())])
def reactivate_patient(patient_id: int):
    return p.reactivate_patient(patient_id)

@router.put('/',dependencies=[Depends(require_roles("receptionist"))])
def Update_Patient(patient_id:int,new:requestpatient):
    return p.update_patient(patient_id,new)

@router.get('/search',dependencies=[Depends(require_roles("receptionist"))])
def Search_Patient(patient_id: int | None = None,
               patient_name: str | None = None,
               phone_number: str | None = None):
    return p.search_patient(patient_id,patient_name,phone_number)

