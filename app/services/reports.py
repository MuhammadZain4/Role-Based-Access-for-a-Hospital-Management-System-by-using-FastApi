from app.repository import reports as r

def get_total_patients():
    return r.get_total_patients()

def get_total_depart_docto():
    return r.get_total_doc_dept()


def get_appointment_summary(period, date):
    return r.get_appointment_summary(period, date)

def get_revenue_outstanding_report(from_date, to_date):
    return r.get_revenue_outstanding_report(from_date, to_date)

def get_low_stock_near_expiry(low_stock_limit: int, days: int):
    return r.get_low_stock_near_expiry(low_stock_limit, days)

def get_lab_test_summary(from_date, to_date):
    return r.get_lab_test_summary(from_date, to_date)


