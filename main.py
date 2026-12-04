from fastapi import FastAPI,Request
from app.routers import users
from app.routers import patient
from app.routers import doctor
from app.routers import appointment
from app.routers import lab
from app.routers import bill
from app.routers import medicine
from app.routers import reports
from app.routers import availability

import time
import logging
import app.config.loggers
from fastapi.middleware.cors import CORSMiddleware
logger=logging.getLogger(__name__)

app=FastAPI(
    title="Hospital Management System",
    description="Medical Endpoints"
)


app.include_router(users.router)
app.include_router(patient.router)
app.include_router(doctor.router)
app.include_router(availability.router)
app.include_router(appointment.router)
app.include_router(lab.router)
app.include_router(bill.router)
app.include_router(medicine.router)
app.include_router(reports.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    duration_ms = (time.time() - start) * 1000
    logger.info(f"{request.method} {request.url.path} -> {response.status_code} ({duration_ms:.1f}ms)")
    return response