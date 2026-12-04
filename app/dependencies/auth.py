import logging
import os
import re

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt

logger = logging.getLogger(__name__)

SECRET_KEY = "SECRET_KEY"
ALGORITHM = "HS256"

security_scheme = HTTPBearer(auto_error=False)  # 401 hum khud raise karte hain


def norm(role) -> str:
    """'Laboratory Staff' / 'laboratory_staff' / 'LaboratoryStaff' -> 'laboratorystaff'."""
    return re.sub(r"[\s_\-]", "", str(role or "")).lower()


def get_current_user(credentials: HTTPAuthorizationCredentials | None = Depends(security_scheme)) -> dict:
    if credentials is None:
        raise HTTPException(status_code=401, detail="Not authenticated")
    try:
        return jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])  # exp bhi check hota hai
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")


def require_roles(*allowed):
    """Admin hamesha allowed hai. require_roles() bina arguments = sirf Admin."""
    allowed_roles = {norm(r) for r in allowed} | {"admin"}

    def checker(user: dict = Depends(get_current_user)) -> dict:
        if norm(user.get("role")) not in allowed_roles:
            raise HTTPException(status_code=403, detail="You do not have permission")
        return user

    return checker