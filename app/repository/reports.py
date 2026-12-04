from sqlalchemy import text
from app.database.connection import engine  
from sqlalchemy.exc import DBAPIError
from fastapi import HTTPException

def get_total_patients():
    with engine.connect() as conn:
        result = conn.execute(text("exec sp_get_total_patients"))
        row = result.mappings().fetchone()
        return dict(row)

def get_total_doc_dept():
    with engine.connect() as conn:
        result = conn.execute(text("exec sp_total_doc_dep"))
        res=result.mappings().all()
    return res 


def get_appointment_summary(period: str, date):
    try:
        with engine.connect() as conn:
            result = conn.execute(
                text("exec sp_appointment_summary @period=:period, @date=:date"),
                {"period": period, "date": date},
            )
            return dict(result.mappings().fetchone())
    except DBAPIError as e:
        if "period must be" in str(e.orig).lower():
            raise HTTPException(status_code=400, detail="Period must be Daily, Weekly or Monthly")
        raise

from sqlalchemy import text
from sqlalchemy.exc import DBAPIError
from fastapi import HTTPException

def get_revenue_outstanding_report(from_date, to_date):
    try:
        with engine.connect() as conn:
            result = conn.execute(
                text("""exec sp_revenue_outstanding_report
                        @from_date=:from_date,
                        @to_date=:to_date"""),
                {"from_date": from_date, "to_date": to_date},
            )
            return dict(result.mappings().fetchone())
    except DBAPIError as e:
        if "from date cannot be after" in str(e.orig).lower():
            raise HTTPException(status_code=400, detail="from_date cannot be after to_date")
        raise


def get_low_stock_near_expiry(low_stock_limit: int, days: int):
    with engine.connect() as conn:
        result = conn.execute(
            text("""exec sp_get_low_stock_near_expiry
                    @low_stock_limit=:low_stock_limit,
                    @days=:days"""),
            {"low_stock_limit": low_stock_limit, "days": days},
        )
        return [dict(row) for row in result.mappings().all()]


def get_lab_status_summary(from_date, to_date):
    try:
        with engine.connect() as conn:
            result = conn.execute(
                text("exec sp_lab_status_summary @from_date=:from_date, @to_date=:to_date"),
                {"from_date": from_date, "to_date": to_date},
            )
            return dict(result.mappings().fetchone())
    except DBAPIError as e:
        if "from date cannot be after" in str(e.orig).lower():
            raise HTTPException(status_code=400, detail="from_date cannot be after to_date")
        raise


def get_lab_test_summary(from_date, to_date):
    try:
        with engine.connect() as conn:
            result = conn.execute(
                text("exec sp_lab_test_summary @from_date=:from_date, @to_date=:to_date"),
                {"from_date": from_date, "to_date": to_date},
            )
            return [dict(row) for row in result.mappings().all()]
    except DBAPIError as e:
        if "from date cannot be after" in str(e.orig).lower():
            raise HTTPException(status_code=400, detail="from_date cannot be after to_date")
        raise