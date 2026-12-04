from pydantic import BaseModel

class request_user(BaseModel):
    user_name:str
    email:str
    password:str
    role:str

class LoginRequest(BaseModel):
    email:str
    password:str