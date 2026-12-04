from fastapi import APIRouter,HTTPException
from app.repository import bill as b
from app.schemas.bill import requestinvoice,requestothercharges,requestedinvoiceid_patientid,InvoiceUpdateSchema
from datetime import date

def get_all_billl():
    return b.get_allbills()

def gen_inv(patient_id:int,new:requestinvoice):
    return b.generate_pat_inv(patient_id,new)

def update_invoice_service(bill_id: int, new_data: InvoiceUpdateSchema):
    updated = b.update_invoice(bill_id, new_data)
    return updated

def add_oth_charges(bill_id:int,new:requestothercharges):
    return b.other_charges(bill_id,new)

def get_inv_id_pat_id(invoice_id:int,patient_id:int):
    return b.retreive_invoices(invoice_id,patient_id)

def paid_bill(bill_id: int, payment_method: str):
    result = b.pay_bill(bill_id, payment_method)
    if result is None:
        raise HTTPException(status_code=404, detail="Invalid bill id")
    return result

def tracking_bill(bill_id:int):
    return b.track_bill(bill_id)

def outstand_amount(bill_id:int,patient_id:int):
    return b.out_amount(bill_id,patient_id)

def generate_reciept(bill_id:int):
    return b.generate_recpt(bill_id)