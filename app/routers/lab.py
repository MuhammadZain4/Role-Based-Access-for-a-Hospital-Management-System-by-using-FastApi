from fastapi import APIRouter,Depends,HTTPException
from app.services import lab as l
from app.schemas.lab import requested_lab_test,LabOrderUpdateSchema
from datetime import date
from fastapi import APIRouter, File, Form, UploadFile
from app.dependencies.auth import require_roles
router=APIRouter(
    prefix='/Lab',
    tags=['Laboratory Management API'],
    dependencies=[Depends(require_roles("doctor","laboratorystaff"))]
)

@router.get('/all-lab-order')
def Get_all_Lab_Orders():
    return l.get_all()

@router.get('/all-lab-test')
def Get_All_Lab_Test():
    return l.get_all_lab_test()

@router.post('/',dependencies=[Depends(require_roles("doctor"))])
def Create_Laboratory_test_Request(new:requested_lab_test):
    return l.create_lab_test(new)

@router.put('/',dependencies=[Depends(require_roles("laboratorystaff"))])
def update_lab_order(order_id: int,new_data: LabOrderUpdateSchema):
    updated = l.update_lab_order_service(order_id, new_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Lab order not found after update.")
    return updated

@router.get("/{order_id}/status")
def get_status(order_id: int|None=None,new_status:str|None=None):
    return l.get_lab_status(order_id,new_status)


@router.get("/lab-result")
def Get_Lab_Results(order_id: int | None = None, patient_id: int | None = None):
    return l.get_lab_results(order_id, patient_id)


@router.post("/report",dependencies=[Depends(require_roles("laboratorystaff"))])
def upload_report(
    patient_id: int = Form(...),
    uploaded_by: int = Form(...),
    file: UploadFile = File(...),
):
    saved = l.upload_report(patient_id, uploaded_by, file)
    return {"message": "Report uploaded successfully", "report": saved}