from app.user.dtos import UserSchema, LoginSchema
from sqlalchemy.orm import Session
from app.user.models import UserModel
from fastapi import HTTPException, Request
from pwdlib import PasswordHash
import jwt
from app.utils.settings import settings
from datetime import datetime, timedelta, timezone

password_hash = PasswordHash.recommended()



def get_password_hash(password: str):
    return password_hash.hash(password)

def verify_password(password: str , hashed_password: str):
    return password_hash.verify(password, hashed_password)


def register(body: UserSchema, db: Session):

    is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if is_user:
        raise HTTPException(status_code=409 , detail="Username already exists.")
    
    is_user = db.query(UserModel).filter(UserModel.email == body.email).first()
    if is_user:
        raise HTTPException(status_code=409 , detail="Email already exists.")
    
    hash_password = get_password_hash(body.password)

    new_user = UserModel(
        name = body.name,
        username = body.username,
        hash_password = hash_password,
        email = body.email
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def login(body: LoginSchema, db: Session):
    user = db.query(UserModel).filter(UserModel.email == body.email).first()

    if not user:
        raise HTTPException(status_code=404 , detail="User doesn't exists")
    
    if not verify_password(body.password, user.hash_password):
        raise HTTPException(status_code=401, detail="You have entered wrong or invalid password.")
    
    exp_time = datetime.now(timezone.utc) + timedelta(minutes=settings.EXP_TIME)

    token = jwt.encode({"_id":user.id, "exp":exp_time},key=settings.SECRET_KEY, algorithm=settings.ALGORITHM)

    return {
        "token": token
    }


def is_authenticated(
    request: Request,
    db: Session
):
    # Get Authorization header
    auth_header = request.headers.get("Authorization")

    if not auth_header:
        raise HTTPException(
            status_code=401,
            detail="Authorization header is missing."
        )

    # Validate Bearer format
    if not auth_header.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Invalid authorization header format."
        )

    # Extract token
    token = auth_header.split(" ", 1)[1]

    try:
        # Decode JWT
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
        )

        user_id = payload.get("_id")

        if user_id is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token payload."
            )

    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=401,
            detail="Token has expired."
        )

    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid token."
        )

    # Find user
    user = db.query(UserModel).filter(UserModel.id == user_id).first()

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found."
        )

    return user