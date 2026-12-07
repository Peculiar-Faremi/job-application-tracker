from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.rate_limit import limit_signup_by_ip
from app.schemas import CreateUser, UserResponse  
from app.services import users as user_service 
from app.rate_limit import limit_signup_by_ip

router = APIRouter(
    prefix="/user",
    tags=["Users"]
)

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED,dependencies=[Depends(limit_signup_by_ip)])
def create_user(new_user: CreateUser, db: Session = Depends(get_db)):
    return user_service.create_user(db, new_user)