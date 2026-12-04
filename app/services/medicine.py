from fastapi import APIRouter,HTTPException
from app.repository import medicine as m
from app.schemas.medicine import requestmedicine,RequestStockMovement,MedicineCreate
from datetime import date


def get_all_med():
    return m.get_allmed()

def create_medicines(new:MedicineCreate):
    result=m.create_med(new)
    return result

def update_medicines(medicine_id:int,new:MedicineCreate):
    return m.upd_medicines(medicine_id,new)

def search_medicine(name:str):
    return m.search_med(name)

def get_low_stock_medicines(limit: int):
    return m.get_low_stock_medicines(limit)

def get_medicine_expiry_status():
    return m.get_medicine_expiry_status()

def record_stock_movement(new: RequestStockMovement):
    return m.record_stock_movement(new)