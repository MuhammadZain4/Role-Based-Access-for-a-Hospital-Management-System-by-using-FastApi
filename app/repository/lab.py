from app.database.connection import engine
from sqlalchemy import text
from app.schemas.lab import requested_lab_test,LabOrderUpdateSchema
from sqlalchemy.exc import DBAPIError
from fastapi import HTTPException
from datetime import date

def get_all_orders():
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_get_all_lab_orders"""))
        res=result.mappings().all()
    return res



def get_all_lab():
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_get_all_lab_test"""))
        res=result.mappings().all()
    return res

def up_lab_ord(order_id: int, new_data: LabOrderUpdateSchema):
    try:
        with engine.begin() as conn:
            result = conn.execute(
                text("""EXEC sp_update_lab_order 
                        @order_id=:order_id, 
                        @patient_id=:patient_id, 
                        @doctor_id=:doctor_id, 
                        @test_id=:test_id, 
                        @status=:status,
                        @ordered_at=:ordered_at"""),
                {
                    "order_id": order_id,
                    "patient_id": new_data.patient_id,
                    "doctor_id": new_data.doctor_id,
                    "test_id": new_data.test_id,
                    "status": new_data.status,
                    "ordered_at": new_data.ordered_at  
                }
            )
            row = result.mappings().fetchone()
            return dict(row) if row else None
            
    except DBAPIError as e:
        raw = str(e.orig)
        msg = raw.lower()
        
        
        text_ = raw.split("[SQL Server]")[-1].split(" (")[0].strip() if "[SQL Server]" in raw else str(e.orig)
        
        
        if "invalid order_id" in msg:
            raise HTTPException(status_code=404, detail="Lab order not found.")
        if "invalid patient_id" in msg:
            raise HTTPException(status_code=404, detail="Patient not found.")
        if "invalid doctor_id" in msg:
            raise HTTPException(status_code=404, detail="Doctor not found.")
        if "invalid test_id" in msg:
            raise HTTPException(status_code=404, detail="Lab test not found.")
        if "invalid status" in msg:
            raise HTTPException(status_code=400, detail="Invalid status. Allowed values: Ordered, In Progress, Completed, Cancelled.")
        if "ordered_at date cannot be null" in msg:
            raise HTTPException(status_code=400, detail="Ordered_at date cannot be null.")
        
        raise HTTPException(status_code=500, detail=f"Database error: {text_}")

def create_lab_test_req(new:requested_lab_test):
    try:
        with engine.connect() as conn:
            result=conn.execute(text("""exec sp_create_lab_test_request
                                        @patient_id=:patient_id,
                                        @doctor_id=:doctor_id,
                                        @test_id=:test_id,
                                        @name=:name
                                    """
                                    ),
                                    {
                                        "patient_id":new.patient_id,
                                        "doctor_id":new.doctor_id,
                                        "test_id":new.test_id,
                                        "name":new.name
                                    }
            )
            conn.commit()
            return{"message":"add lab test successfully"}
    except DBAPIError as e:
        msg = str(e.orig).lower()
        if "patient not found" in msg:
            raise HTTPException(status_code=404, detail="Invalid patient id")
        if "doctor not found" in msg:
            raise HTTPException(status_code=404, detail="Invalid doctor id")
        if "test not found" in msg:
            raise HTTPException(status_code=404, detail="Invalid test id")
        raise

def get_lab_status(order_id: int,new_status:str):
    with engine.connect() as conn:
        result = conn.execute(
            text("exec sp_get_lab_order_status @order_id=:order_id,@new_status=:new_status"),
            {"order_id": order_id,
             "new_status":new_status},
        )
        row = result.mappings().first()
    return row 


def get_lab_res(order_id: int | None, patient_id: int | None):
    with engine.connect() as conn:
        result = conn.execute(
            text("""exec sp_get_lab_results
                    @order_id=:order_id,
                    @patient_id=:patient_id"""),
            {"order_id": order_id, "patient_id": patient_id},
        )
        return [dict(row) for row in result.mappings().all()]


def save_report(patient_id, uploaded_by, original_filename, stored_filename, content_type, file_size):
    try:
        with engine.begin() as conn:
            result = conn.execute(
                text("""exec sp_save_report
                        @patient_id=:patient_id,
                        @uploaded_by=:uploaded_by,
                        @original_filename=:original_filename,
                        @stored_filename=:stored_filename,
                        @content_type=:content_type,
                        @file_size=:file_size"""),
                {
                    "patient_id": patient_id,
                    "uploaded_by": uploaded_by,
                    "original_filename": original_filename,
                    "stored_filename": stored_filename,
                    "content_type": content_type,
                    "file_size": file_size,
                },
            )
            row = result.mappings().fetchone()
            return dict(row) if row else None
    except DBAPIError as e:
        msg = str(e.orig).lower()
        if "patient not found" in msg:
            raise HTTPException(status_code=404, detail="Invalid patient id")
        if "user not found" in msg:
            raise HTTPException(status_code=404, detail="Invalid user id")
        raise

