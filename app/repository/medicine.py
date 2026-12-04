from app.database.connection import engine
from sqlalchemy import text
from app.schemas.medicine import requestmedicine,RequestStockMovement,MedicineCreate
from sqlalchemy.exc import DBAPIError
from fastapi import HTTPException
from datetime import date

def get_allmed():
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_get_all_medicine"""))
        res=result.mappings().all()
    return res

def create_med(new:MedicineCreate):
    try:
        with engine.connect() as conn:
            result=conn.execute(text("""exec sp_create_medicines
                                        @name=:name,
                                        @unit_price=:unit_price,
                                        @quantity=:quantity,
                                        @expiry_date=:expiry_date
                                    """),
                                    {
                                        "name":new.name,
                                        "unit_price":new.unit_price,
                                        "quantity":new.quantity,
                                        "expiry_date":new.expiry_date
                                    }
            )
            conn.commit()
            return {"message":"medicine add successfully"}
    except DBAPIError as e:
        msg=str(e.orig).lower()
        if 'provice name and unit price' in msg:
            raise HTTPException(status_code=401,detail='must provice name and unit price')
        if 'be greater than zero' in msg:
            raise HTTPException(status_code=401,detail='unit price must be greater than zero')
        if 'name must be unique' in msg:
            raise HTTPException(status_code=401,detail='name must be unique')
        raise


def upd_medicines(medicine_id:int,new:MedicineCreate):
    try:
        with engine.connect() as conn:
            result=conn.execute(text("""exec sp_update_medicine
                                        @medicine_id=:medicine_id,
                                        @name=:name,
                                        @unit_price=:unit_price,
                                        @quantity=:quantity,
                                        @expiry_date=:expiry_date
                                    """),
                                    {
                                        'medicine_id':medicine_id,
                                        'name':new.name,
                                        'unit_price':new.unit_price,
                                        "quantity":new.quantity,
                                        "expiry_date":new.expiry_date
                                    }
            )
            conn.commit()
            return{"message":"update medicine successfully"}
    except DBAPIError as e:
        msg=str(e.orig).lower()
        if 'invalid medicine id' in msg:
            raise HTTPException(status_code=400, detail='Invalid medicine ID.') 
        elif 'medicine name must be unique' in msg: 
            raise HTTPException(status_code=400, detail='Medicine name must be unique.')
        elif 'quantity must be greater than 0' in msg:
            raise HTTPException(status_code=400, detail='Quantity must be greater than 0.')
        elif 'unit_price must be greater than 0' in msg:
            raise HTTPException(status_code=400, detail='Unit_price must be greater than 0.')
        raise
def search_med(name:str):
    try:
        with engine.connect() as conn:
            result=conn.execute(text("""exec sp_search_medicine
                                        @name=:name
                                    """
                                    ),
                                    {
                                        "name":name
                                    }
                                    )
            res=result.mappings().all()
        return res
    except DBAPIError as e:
        msg=str(e.orig).lower()
        if 'not found' in msg:
            raise HTTPException(status_code=401,detail='medicine name not found')
        raise

def get_low_stock_medicines(limit: int):
    with engine.connect() as conn:
        result = conn.execute(
            text("exec sp_get_low_stock_medicines @limit=:limit"),
            {"limit": limit},
        )
        return [dict(row) for row in result.mappings().all()]


def get_medicine_expiry_status():
    with engine.connect() as conn:
        result = conn.execute(text("exec sp_get_medicine_expiry_status"))
        return [dict(row) for row in result.mappings().all()]


def record_stock_movement(new: RequestStockMovement):
    try:
        with engine.begin() as conn:          # commit/rollback khud
            result = conn.execute(
                text("""exec sp_record_stock_movement
                        @inventory_id=:inventory_id,
                        @transaction_type=:transaction_type,
                        @quantity=:quantity,
                        @reason=:reason,
                        @performed_by=:performed_by"""),
                {
                    "inventory_id": new.inventory_id,         
                    "transaction_type": new.transaction_type,
                    "quantity": new.quantity,
                    "reason": new.reason,
                    "performed_by": new.performed_by,
                },
            )
            row = result.mappings().fetchone()
            return dict(row) if row else None
    except DBAPIError as e:
        msg = str(e.orig).lower()
        if "inventory not found" in msg:
            raise HTTPException(status_code=404, detail="Invalid inventory id")
        if "user not found" in msg:
            raise HTTPException(status_code=404, detail="Invalid user id")
        if "insufficient stock" in msg:
            raise HTTPException(status_code=409, detail="Insufficient stock for this deduction")
        if "type must be" in msg or "quantity must be" in msg:
            raise HTTPException(status_code=400, detail="Invalid transaction type or quantity")
        raise