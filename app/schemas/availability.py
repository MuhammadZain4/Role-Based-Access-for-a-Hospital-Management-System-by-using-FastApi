from datetime import time
from pydantic import BaseModel, Field, field_validator, model_validator

DAYS = {"Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"}


class AvailabilitySlot(BaseModel):
    available_day: str
    room_no: int = Field(gt=0)
    start_time: time
    end_time: time

    @field_validator("available_day")
    @classmethod
    def check_day(cls, v: str):
        v = v.strip().capitalize()
        if v not in DAYS:
            raise ValueError("available_day must be a weekday name, e.g. Tuesday")
        return v

    @model_validator(mode="after")
    def check_hours(self):
        if self.start_time >= self.end_time:
            raise ValueError("start_time must be before end_time")
        if self.start_time < time(17, 0) or self.end_time > time(22, 0):
            raise ValueError("working hours must be between 17:00 and 22:00")
        return self


class RequestAvailability(AvailabilitySlot):      
    doctor_id: int = Field(gt=0)


class UpdateAvailability(AvailabilitySlot):       
    pass