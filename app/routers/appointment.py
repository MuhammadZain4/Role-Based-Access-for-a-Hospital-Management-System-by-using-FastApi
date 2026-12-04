from fastapi import APIRouter,Depends
from app.services import appointment as ap
from app.schemas.appoint import requestappoint,request_res_cancel_appoint
from datetime import date
from app.dependencies.auth import require_roles
router=APIRouter(
    prefix='/appointment',
    tags=['Appointment Management APIS'],
    dependencies=[Depends(require_roles("receptionist", "doctor"))]
)

@router.get('/all-appointment')
def Get_all_Appointments():
    return ap.get_all()

@router.get('/')
def Get_Appointment_Details(appointment_id:int):
    return ap.get_appointment(appointment_id)

@router.post('/',dependencies=[Depends(require_roles("receptionist"))])
def Appointment_Booking(new:requestappoint):
    return ap.book_appointment(new)

@router.get('/get-appointment-details')
def Retreive_Appointments(patient_id:int |None=None,
                          doctor_id:int |None=None,
                          appointment:date |None=None,
                          status:str |None=None):
    return ap.retreive_appoint_details(patient_id,doctor_id,appointment,status)


@router.put('/',dependencies=[Depends(require_roles("receptionist"))])
def Reschedule_and_Cancel_Appointment(appointment_id:int,new:request_res_cancel_appoint):
    return ap.rescedule_cancel_appointment(appointment_id,new)