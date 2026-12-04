from app.database.connection import engine
from sqlalchemy import text
from app.schemas.bill import requestinvoice,requestothercharges,requestedinvoiceid_patientid,InvoiceUpdateSchema
from sqlalchemy.exc import DBAPIError
from fastapi import HTTPException
from datetime import date


def get_allbills():
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_get_all_invoices"""))
        res=result.mappings().all()
    return res

def generate_pat_inv(patient_id:int,new:requestinvoice):
    try:
        with engine.connect() as conn:
            result=conn.execute(text("""exec sp_generate_patient_invoice
                                        @patient_id=:patient_id,
                                        @total_amount=:total_amount,
                                        @status=:status,
                                        @created_at=:created_at"""
                                    ),
                                    {
                                        "patient_id":patient_id,
                                        "total_amount":new.total_amount,
                                        "status":new.status,
                                        "created_at":new.created_at
                                    }
            )
            conn.commit()
            return{"message":"invoice generate successfully"}
    except DBAPIError as e:
        msg = str(e.orig).lower()
        if 'patient id not found' in msg:
            raise HTTPException(status_code=401,detail='patient not found')
        if 'pending paid or cancelled only' in msg:
            raise HTTPException(status_code=402,detail='status must be pending,paid or cancelled only')
        raise


def update_invoice(bill_id: int, new_data: InvoiceUpdateSchema):
    try:
        with engine.begin() as conn:
            result = conn.execute(
                text("""EXEC sp_update_invoice 
                        @bill_id=:bill_id, 
                        @patient_id=:patient_id, 
                        @total_amount=:total_amount, 
                        @status=:status,
                        @created_at=:created_at,
                        @payment_method=:payment_method,
                        @paid_at=:paid_at"""),
                {
                    "bill_id": bill_id,
                    "patient_id": new_data.patient_id,
                    "total_amount": new_data.total_amount,
                    "status": new_data.status,
                    "created_at": new_data.created_at,
                    "payment_method": new_data.payment_method,
                    "paid_at": new_data.paid_at
                }
            )
            row = result.mappings().fetchone()
            return dict(row) if row else None
            
    except DBAPIError as e:
        raw = str(e.orig)
        msg = raw.lower()
        text_ = raw.split("[SQL Server]")[-1].split(" (")[0].strip() if "[SQL Server]" in raw else str(e.orig)
        
        if "invalid bill_id" in msg:
            raise HTTPException(status_code=404, detail="Invoice not found.")
        if "invalid patient_id" in msg:
            raise HTTPException(status_code=404, detail="Patient not found.")
        if "cannot be negative" in msg:
            raise HTTPException(status_code=400, detail="Total amount cannot be negative.")
        if "invalid status" in msg:
            raise HTTPException(status_code=400, detail="Invalid status. Allowed: Pending, Paid, Cancelled.")
        
        raise HTTPException(status_code=500, detail=f"Database error: {text_}")


def other_charges(bill_id:int,new:requestothercharges):
    try:
        with engine.connect() as conn:
            reuslt=conn.execute(text("""exec sp_other_service_charges
                                        @bill_id=:bill_id,
                                        @description=:description,
                                        @charge_type=:charge_type,
                                        @amount=:amount
                                    """
                                    ),
                                    {
                                        "bill_id":bill_id,
                                        "description":new.description,
                                        "charge_type":new.charge_type,
                                        "amount":new.amount
                                    }
            )
            conn.commit()
            return {"message":"other expenses added successfully"}
    except DBAPIError as e:
        msg = str(e.orig).lower()
        if 'bill id not found' in msg:
            raise HTTPException(status_code=402,detail='bill not found')
        if 'charge type must be' in msg :
            raise HTTPException(status_code=403,detail='charge type must be Consultation, Labortory,Pharmacy or Other')
        if 'amount cannot be' in msg :
            raise HTTPException(status_code=403,detail='amount cannot be negative')
        raise
def retreive_invoices(invoice_id:int,patient_id:int):
    try:
        with engine.connect() as conn:
            result=conn.execute(text("""exec sp_retreive_invoices
                                        @invoice_id=:invoice_id,
                                        @patient_id=:patient_id
                                        
                                    """),
                                    {
                                        "invoice_id":invoice_id,
                                        "patient_id":patient_id
                                    }
            )
            res=result.mappings().all()
        return res
    except DBAPIError as e:
        msg = str(e.orig).lower()
        if 'provide bill id or patient id' in msg:
            raise HTTPException(status_code=402,detail='add bill id or patient id')
        if 'bill id not found' in msg:
            raise HTTPException(status_code=403,detail='bill id not found')
        if 'patient id not found' in msg:
            raise HTTPException(status_code=404,detail='patient id not found')
        raise


def pay_bill(bill_id: int, payment_method: str):
    try:
        with engine.begin() as conn:
            result = conn.execute(
                text("exec sp_pay_billss @bill_id=:bill_id, @payment_method=:payment_method"),
                {"bill_id": bill_id, "payment_method": payment_method},
            )
            row = result.mappings().fetchone()
            return dict(row) if row else None
    except DBAPIError as e:
        msg = str(e.orig).lower()
        if "bill not found" in msg:
            raise HTTPException(status_code=404, detail="Invalid bill id")
        if "payment method must be" in msg:
            raise HTTPException(status_code=400, detail="Payment method must be Cash or Card")
        if "already paid" in msg or "cannot be paid" in msg:
            raise HTTPException(status_code=409, detail="Bill is already paid or cancelled")
        raise

def track_bill(bill_id:int):
    try:
        with engine.connect() as conn:
            result=conn.execute(text("""exec sp_track_bill
                                        @bill_id=:bill_id
                                    """
                                    ),
                                    {
                                        "bill_id":bill_id
                                    }
            )
            res=result.mappings().all()
        return res
    except DBAPIError as e:
        msg=str(e.orig).lower()
        if 'bill id not found' in msg:
            raise HTTPException(status_code=404,detail='id not found')
        raise

def out_amount(bill_id:int,patient_id:int):
    try:
        with engine.connect() as conn:
            result=conn.execute(text("""exec sp_calculate_outstanding_blnc
                                        @bill_id=:bill_id,
                                        @patient_id=:patient_id
                                    """
                                    ),
                                    {
                                        "bill_id":bill_id,
                                        "patient_id":patient_id
                                    }
            )
            res=result.mappings().all()
        return res
    except DBAPIError as e:
        msg=str(e.orig).lower()
        if 'provide patient id or bill_id' in msg:
            raise HTTPException(status_code=401,detail='please provide patient id or bill_id ')
        if 'bill id not found' in msg:
             raise HTTPException(status_code=402,detail='bill id not found')
        if 'patient_id not found' in msg:
            raise HTTPException(status_code=404,detail='patient id not found')
        raise

def generate_recpt(bill_id:int):
    try:
        with engine.connect() as conn:
            result=conn.execute(text("""exec sp_generate_receipt
                                    @bill_id=:bill_id
                                """),
                                {
                                    "bill_id":bill_id
                                }
            )
            res=result.mappings().all()
        return res
    except DBAPIError as e:
        msg=str(e.orig).lower()
        if 'provide bill_id' in msg:
            raise HTTPException(status_code=401,detail='please provide bill id')
        if 'bill_id not found' in msg:
            raise HTTPException(status_code=402,detail='bill id not found')
        raise