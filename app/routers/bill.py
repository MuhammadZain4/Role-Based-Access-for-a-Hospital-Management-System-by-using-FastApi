from fastapi import APIRouter,Depends,HTTPException
from app.services import bill as bi
from app.schemas.bill import requestinvoice,requestothercharges,PayBill,InvoiceUpdateSchema
from datetime import date
from app.dependencies.auth import require_roles

router=APIRouter(
    prefix='/invoice',
    tags=['Invoice Managements'],
    dependencies=[Depends(require_roles("receptionist"))],
)

@router.get('/all-invoices')
def Get_All_Bills():
    return bi.get_all_billl()

@router.post('/')
def Generate_Patient_Invoice(patient_id:int,new:requestinvoice):
    return bi.gen_inv(patient_id,new)

@router.post('/add-other-charges')
def Add_Other_Service_Charges(bill_id:int,new:requestothercharges):
    return bi.add_oth_charges(bill_id,new)


@router.put("/update/{bill_id}",dependencies=[Depends(require_roles())])
def update_invoice_route(bill_id: int, new_data: InvoiceUpdateSchema):
    updated = bi.update_invoice_service(bill_id, new_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Invoice not found.")
    return updated

@router.get('/')
def GetInvoices_by_Patient_ID_OR_Invoice_ID(invoice_id:int|None=None,patient_id:int|None=None):
    return bi.get_inv_id_pat_id(invoice_id,patient_id)

@router.put("/{bill_id}/pay")
def paying_bill(bill_id: int, new: PayBill):
    paid = bi.paid_bill(bill_id, new.payment_method)
    return {"message": "Payment recorded successfully", "bill": paid}

@router.get('/track-bill')
def Track_bill_details(bill_id:int):
    return bi.tracking_bill(bill_id)

@router.get('/outsatndig-amount')
def Outstanding_Amount(bill_id:int |None=None, patient_id:int|None=None):
    return bi.outstand_amount(bill_id,patient_id)

@router.get('/generate-receipt')
def Generate_Receipt(bill_id:int):
    return bi.generate_reciept(bill_id)