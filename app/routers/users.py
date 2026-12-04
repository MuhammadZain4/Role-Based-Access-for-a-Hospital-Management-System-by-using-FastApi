from app.services import users as u
from fastapi import FastAPI,APIRouter,Depends
from app.schemas.users import request_user,LoginRequest
from app.dependencies.auth import require_roles  
router=APIRouter(
    prefix='/auth',
    tags=['Authentication']
)

@router.post("/signup", dependencies=[Depends(require_roles("admin"))])
def sign_up(new:request_user):
    return u.signup(new)

@router.post('/login')
def login_user(log:LoginRequest):
    return u.login(log.email,log.password)