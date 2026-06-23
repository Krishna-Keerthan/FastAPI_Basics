from fastapi import Request, HTTPException
from sqlalchemy.orm import Session
import jwt
from app.utils.settings import settings
from app.user.models import UserModel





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