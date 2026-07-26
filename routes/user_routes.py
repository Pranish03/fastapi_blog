from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from controllers import user_controller
from database import get_db
from schemas.user import UserCreate, UserOut

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=UserOut)
def register_user(user: UserCreate, db: Session = Depends(get_db)):  # noqa: B008
    existing_user = user_controller.get_user_by_email(db, user.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="User already registered")
    return user_controller.create_user(db, user)
