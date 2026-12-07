from datetime import datetime, timedelta, timezone
import hashlib
import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session
from database import get_db
from models import User

SECRET = "UPIP-DEMO-ONLY-CHANGE-IN-PRODUCTION"
security = HTTPBearer()

def hash_password(password: str) -> str:
    return hashlib.sha256(("upip-demo-salt:" + password).encode()).hexdigest()

def create_token(user: User) -> str:
    payload = {"sub": user.username, "role": user.role, "exp": datetime.now(timezone.utc) + timedelta(hours=8)}
    return jwt.encode(payload, SECRET, algorithm="HS256")

def current_user(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)) -> User:
    try:
        payload = jwt.decode(credentials.credentials, SECRET, algorithms=["HS256"])
        user = db.query(User).filter_by(username=payload["sub"]).first()
    except Exception:
        user = None
    if not user:
        raise HTTPException(401, "Invalid or expired login token")
    return user

def require_role(*roles):
    def checker(user: User = Depends(current_user)):
        if user.role not in roles:
            raise HTTPException(403, "This feature is available to government officials only")
        return user
    return checker
