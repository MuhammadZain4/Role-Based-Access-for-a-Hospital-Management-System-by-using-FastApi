from app.database.connection import engine
from sqlalchemy import text
from app.schemas.doc import requestdoctor,requestdepartment,assigndoctor


def get_all_doc():
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_get_all_doctor"""))
        res=result.mappings().all()
    return res

def get_doctor_by_id(doctor_id:int):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_get_doctor_by_id
                                    @doctor_id=:doctor_id
                                """
                                ),
                                {
                                    "doctor_id":doctor_id
                                }
        )
        res=result.mappings().all()
    return res

def create_doctor(new:requestdoctor):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_create_doctor
                                    @user_id=:user_id,
                                    @department_id=:department_id,
                                    @docter_name=:docter_name,
                                    @specialization=:specialization,
                                    @phone=:phone
                                """),
                                {
                                    "user_id":new.user_id,
                                    "department_id":new.department_id,
                                    "docter_name":new.docter_name,
                                    "specialization":new.specialization,
                                    "phone":new.phone
                                }
        )
        #row=result.fetchone()
        conn.commit()
        return {"message":"doctor added successfully"}

def upd_doc(doctor_id:int,new:requestdoctor):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_update_doctor
                                    @doctor_id=:doctor_id,
                                    @user_id=:user_id,
                                    @department_id=:department_id,
                                    @docter_name=:docter_name,
                                    @specialization=:specialization,
                                    @phone=:phone
                                """
                                ),
                                {
                                    "doctor_id":doctor_id,
                                    "user_id":new.user_id,
                                    "department_id":new.department_id,
                                    "docter_name":new.docter_name,
                                    "specialization":new.specialization,
                                    "phone":new.phone  
                                })
        conn.commit()
        return {"message":"update doctor details successfully"}


def create_dept(new:requestdepartment):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_create_department
                                    @name=:name,
                                    @description=:description
                                """
                                ),
                                {
                                    "name":new.name,
                                    "description":new.description
                                }
        )
        conn.commit()
        return{"message":"department added successfully"}


def get_department_by_id(department_id:int):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_get_department_by_id
                                    @department_id=:department_id
                                """
                                ),
                                {
                                    "department_id":department_id
                                }
        )
        res=result.mappings().all()
    return res


def get_all_department():
    with engine.connect() as conn:
        result=conn.execute(text("exec sp_get_department")
        )
        res=result.mappings().all()
    return res

def upd_dept(department_id:int,new:requestdepartment):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_update_department
                                    @department_id=:department_id,
                                    @name=:name,
                                    @description=:description
                                """
                                ),
                                {
                                    "department_id":department_id,
                                    "name":new.name,
                                    "description":new.description
                                })
        conn.commit()
        return{"message":"update department successully"}


def del_dept(department_id:int):
    with engine.connect()as conn:
        result=conn.execute(text("""exec sp_delete_department
                                    @department_id=:department_id
                                """
                                ),
                                {
                                    "department_id":department_id
                                })
        conn.commit()
        return{"message":"department deleted successfully"}


def assign_dept_to_doc(new:assigndoctor):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_assign_doctor_to_department
                                    @doctor_id=:doctor_id,
                                    @department_id=:department_id
                                """),
                                {
                                    "doctor_id":new.doctor_id,
                                    "department_id":new.department_id
                                })
        conn.commit()
        return{"message":"assign deoctor to department succesfuly"}


#4. Store doctor specialization and availability.
def get_doc_spec_and_avai(doctor_id:int):
    with engine.connect() as conn:
        result=conn.execute(text("""exec usp_get_doctor_specialization_availability
                                    @doctor_id=:doctor_id
                                """
                                ),
                                {
                                    "doctor_id":doctor_id
                                }
        )
        res = result.mappings().fetchone()
        return res

#5. Retrieve doctors by department or specialization. 
def get_deoctor_by_dept_or_spec(department_id:int,specialization:str):
    with engine.connect() as conn:
        result=conn.execute(text("""exec sp_reterieve_doctor_by_dept
                                    @department_id=:department_id,
                                    @specialization=:specialization
                                """
                                ),
                                {
                                    "department_id":department_id,
                                    "specialization":specialization
                                }
        )
        res=result.mappings().fetchone()
    return res


