from fastapi import Request, HTTPException, status, Depends
from src.utils.settings import settings
from src.utils.db import get_db
from src.user.models import UserModel
from sqlalchemy.orm import Session
import jwt
from jwt import InvalidTokenError

def is_authenticated(request: Request, db: Session = Depends(get_db)):
    try:
        token = request.headers.get("authorization")

        if not token:
            raise HTTPException(
                status_code=401,
                detail="Authorization header missing"
            )

        if not token.startswith("Bearer "):
            raise HTTPException(
                status_code=401,
                detail="Invalid token format"
            )

        token = token.split(" ")[1]
        
        try:
            data = jwt.decode(
                token,
                settings.SECRET_KEY,
                algorithms=[settings.ALGORITHM]
            )
        except jwt.ExpiredSignatureError:
            raise HTTPException(status_code=401, detail="Token expired")
        except jwt.InvalidTokenError:
            raise HTTPException(status_code=401, detail="Invalid token")

        user_id = data.get("_id")

        user = db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user:
            raise HTTPException(status_code=401, detail="Unauthorized")

        return user
    except InvalidTokenError:
        raise HTTPException(status_code=401, detail="Unauthorized")
