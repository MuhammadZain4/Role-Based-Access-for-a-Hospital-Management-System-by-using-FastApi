from fastapi import APIRouter,HTTPException
from app.repository import lab as l
from app.schemas.lab import requested_lab_test,LabOrderUpdateSchema
from datetime import date

def get_all():
    return l.get_all_orders()

def get_all_lab_test():
    return l.get_all_lab()

def update_lab_order_service(order_id: int, new_data: LabOrderUpdateSchema):
    updated_order = l.up_lab_ord(order_id, new_data)
    if not updated_order:
        return None
    return updated_order

def create_lab_test(new:requested_lab_test):
    return l.create_lab_test_req(new)

def get_lab_status(order_id: int,new_status:str):
    result = l.get_lab_status(order_id,new_status)
    if result is None:
        raise HTTPException(status_code=404, detail="Invalid order id")
    return result

def get_lab_results(order_id, patient_id):
    return l.get_lab_res(order_id, patient_id)




import uuid
from pathlib import Path
from fastapi import HTTPException, UploadFile


UPLOAD_DIR = Path("uploads/reports")          # project ke andar, public folder se bahar
MAX_SIZE = 5 * 1024 * 1024                    # 5 MB

# extension -> (content_type, file ke shuru ke bytes)
ALLOWED = {
    ".pdf":  ("application/pdf", b"%PDF-"),
    ".png":  ("image/png",       b"\x89PNG\r\n\x1a\n"),
    ".jpg":  ("image/jpeg",      b"\xff\xd8\xff"),
    ".jpeg": ("image/jpeg",      b"\xff\xd8\xff"),
}

def upload_report(patient_id: int, uploaded_by: int, file: UploadFile):
    original_name = Path(file.filename or "").name[:255]     # sirf naam, folder ka hissa nahi
    ext = Path(original_name).suffix.lower()

    if ext not in ALLOWED:
        raise HTTPException(status_code=400, detail="Only PDF, PNG and JPG files are allowed")

    content_type, magic = ALLOWED[ext]

    data = file.file.read(MAX_SIZE + 1)                      # limit se sirf 1 byte zyada padho
    if len(data) > MAX_SIZE:
        raise HTTPException(status_code=413, detail="File too large (max 5 MB)")
    if len(data) == 0:
        raise HTTPException(status_code=400, detail="File is empty")
    if not data.startswith(magic):
        raise HTTPException(status_code=400, detail="File content does not match its type")

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    stored_name = f"{uuid.uuid4().hex}{ext}"                 # random naam, user ka nahi
    path = UPLOAD_DIR / stored_name
    path.write_bytes(data)

    try:
        return l.save_report(patient_id, uploaded_by, original_name, stored_name, content_type, len(data))
    except Exception:
        path.unlink(missing_ok=True)                         # DB fail ho to file bhi hata do
        raise