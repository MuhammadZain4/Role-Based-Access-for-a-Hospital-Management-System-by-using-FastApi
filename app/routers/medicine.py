from fastapi import APIRouter,Depends
from app.services import medicine as me
from app.schemas.medicine import requestmedicine,RequestStockMovement,MedicineCreate
from datetime import date
from app.dependencies.auth import require_roles
router=APIRouter(
    prefix='/med',
    tags=['Pharmacy and Inventory Management '],
    dependencies=[Depends(require_roles("pharmacystaff"))],
)

@router.get('/all-medicine')
def Get_all_Medicines():
    return me.get_all_med()

@router.post('/')
def Add_Medicine(new:MedicineCreate):
    return me.create_medicines(new)

@router.put('/')
def Updated_Medicine(medicine_id:int,new:MedicineCreate):
    return me.update_medicines(medicine_id,new)

@router.get('/')
def Search_Medicine_by_Name(name:str):
    return me.search_medicine(name)
    

@router.get("/low-stock")              
def get_low_stock_medicines(limit: int = 20):
    return me.get_low_stock_medicines(limit)


@router.get("/expiry-status")              
def get_medicine_expiry_status():
    return me.get_medicine_expiry_status()


@router.post("/stock-movement")
def record_stock_movement(new: RequestStockMovement):
    recorded = me.record_stock_movement(new)
    return {"message": "Stock movement recorded successfully", "transaction": recorded}