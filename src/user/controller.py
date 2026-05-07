from src.user.dtos import UserSchema, LoginSchema
from sqlalchemy.orm import Session
from src.user.models import UserModel
from fastapi import HTTPException, status, Request
from pwdlib import PasswordHash
from src.utils.settings import settings
import jwt
from jwt.exceptions import InvalidTokenError
from datetime import datetime, timedelta

# 🔐 Password hashing setup
password_hash = PasswordHash.recommended()

def get_password_hash(password: str):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password,hashed_password)

# 🚀 Register User
def register(body: UserSchema, db: Session):

    # ✅ Check if username already exists
    is_username = db.query(UserModel).filter(UserModel.username == body.username).first()
    if is_username:
        raise HTTPException(status_code=400, detail="Username already exists")

    # ✅ Check if email already exists
    is_email = db.query(UserModel).filter(UserModel.email == body.email).first()
    if is_email:
        raise HTTPException(status_code=400, detail="Email already exists")

    # ✅ Hash password
    hashed_password = get_password_hash(body.password)

    # ✅ Create new user
    new_user = UserModel(
        name=body.name,
        username=body.username,
        hash_password=hashed_password,
        email=body.email,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "status": "User created successfully",
        "data": new_user
    }

def login_user(body:LoginSchema, db:Session):
    user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Entered wrong crendiatials ")
    
    if not verify_password(body.password, user.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Entered wrong crendiatials ")
    
    exp_time = datetime.now() + timedelta(minutes=settings.EXP_TIME)
    print(exp_time)
    token = jwt.encode({"_id":user.id, "exp":exp_time}, settings.SECRET_KEY, settings.ALGORITHM )

    return {"token":token} 

##TOKENS

def is_authenticated(request: Request, db: Session):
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
