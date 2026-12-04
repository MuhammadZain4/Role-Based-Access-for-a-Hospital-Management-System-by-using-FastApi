from app.database.connection import engine 
from app.schemas.users import request_user
from sqlalchemy import text
from sqlalchemy.exc import DBAPIError
from fastapi import HTTPException

def create_user(hashed_password:str,new:request_user):
    try:
        with engine.connect() as conn:
            result=conn.execute(text("""exec sp_create_user
                                        @user_name=:user_name,
                                        @email=:email,
                                        @hashed_password=:hashed_password,
                                        @role=:role
                                    """),
                                    {
                                        "user_name":new.user_name,
                                        "email":new.email,
                                        "hashed_password":hashed_password,
                                        "role":new.role
                                    }
            )
            conn.commit()
            return {"message": "user created successfully"}
    except DBAPIError as e:
        msg=str(e.orig).lower()
        if 'role must be' in msg:
            raise HTTPException(status_code=401,detail='role must be Admin,Doctor,Receptionist,LaboratoryStaff and PharmacyStaff')
        if 'already exist' in msg:
            raise HTTPException(status_code=405,detail='email already exists')

def get_email(email:str):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_get_user_by_email
                                    @email=:email
                                """
                                ),
                                {
                                    "email":email
                                }
        )
        res=result.mappings().first()
    return res
        
        