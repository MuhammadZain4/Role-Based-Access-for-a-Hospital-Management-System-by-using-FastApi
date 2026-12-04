from fastapi import APIRouter,Depends
from app.dependencies.auth import require_roles
from app.services import doctor as d
from app.schemas.doc import requestdoctor,requestdepartment,assigndoctor

router=APIRouter(
    prefix='/doctor',
    tags=['Doctor and Department Management API'],
    dependencies=[Depends(require_roles("receptionist","doctor"))],
)

@router.get('/all-doctor')
def GET_ALL_DOCTORS_DETAILS():
    return d.get_all_doctors()

@router.get('/')
def get_doctor_by_ID(doctor_id:int):
    return d.get_by_id(doctor_id)

@router.post('/',dependencies=[Depends(require_roles())])
def Create_Doctor(new:requestdoctor):
    return d.add_doctor_detail(new)

@router.put('/',dependencies=[Depends(require_roles())])
def Update_Doctor_Details(doctor_id:int,new:requestdoctor):
    return d.update_doctor(doctor_id,new)

@router.post('/{add doctor}',dependencies=[Depends(require_roles())])
def ADD_Department_details(new:requestdepartment):
    return d.create_department(new)

@router.get('/doctor-availability')
def Get_Doctor_Availablity_and_Specialization(doctor_id:int):
    return d.storedocavail(doctor_id)

@router.get('/retreive-doctordepartment-specialization')
def Retreive_doctor_by_Department_and_Specialization(department_id:int | None=None,specialization:str | None=None):
    return d.retriev_doctor_by_department_and_specialization(department_id,specialization)


@router.get("/departments")       
def get_all_departments():
    return d.get_all_dept()

@router.get('/{dept_by_id}')
def Get_Departments_By_ID(department_id:int):
    return d.get_dept_by_id(department_id)

@router.put('/update-by-id', dependencies=[Depends(require_roles())])
def Update_Department(department_id:int,new:requestdepartment):
    updated= d.update_department(department_id,new)
    return updated

@router.delete('/delete-by-id', dependencies=[Depends(require_roles())])
def Delete_Department(department_id:int):
    return d.delete_department(department_id)

@router.put('/assign-department', dependencies=[Depends(require_roles())])
def Assign_department_to_Doctor(new:assigndoctor):
    return d.assign_dept_to_doctor(new)
