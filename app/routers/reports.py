from fastapi import APIRouter,Depends
from app.services import reports as s
from app.dependencies.auth import require_roles

router = APIRouter(
    prefix="/reports", 
    tags=["Reports"]
)

@router.get("/total-patients", dependencies=[Depends(require_roles())])
def get_total_patients():
    return s.get_total_patients()

@router.get("/-calculate-doctor-department", dependencies=[Depends(require_roles("receptionist"))])
def get_doctors_and_department():
    return s.get_total_depart_docto()


from datetime import date

@router.get("/appointment-summary", dependencies=[Depends(require_roles("receptionist", "doctor"))])
def get_appointment_summary(
    period: str,
    date: date | None = None,
):
    return s.get_appointment_summary(period, date)

from datetime import date

@router.get("/revenue-outstanding", dependencies=[Depends(require_roles("receptionist"))])
def get_revenue_outstanding_report(from_date: date | None = None, to_date: date | None = None):
    return s.get_revenue_outstanding_report(from_date, to_date)


@router.get("/low-stock-near-expiry", dependencies=[Depends(require_roles("pharmacystaff"))])      
def get_low_stock_near_expiry(low_stock_limit: int = 20, days: int = 30):
    return s.get_low_stock_near_expiry(low_stock_limit, days)

@router.get("/lab-test-summary", dependencies=[Depends(require_roles("doctor", "laboratorystaff"))])
def get_lab_test_summary(from_date: date | None = None, to_date: date | None = None):
    return s.get_lab_test_summary(from_date, to_date)