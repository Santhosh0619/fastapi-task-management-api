from fastapi import APIRouter, Depends, HTTPException, status
from app.core.security import hash_password, verify_password, create_token, get_current_user, admin_only
from app.db.database import get_db
from app.schemas.user import UserCreate, UserResponse, UserLogin, Token
from app.models.user import User
from sqlalchemy.orm import Session

router=APIRouter(prefix="/auth",tags=["Authentication"])

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register_user(user: UserCreate, db:Session=Depends(get_db)):

    existing_user=db.query(User).filter(User.email==user.email).first()

    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User's email already registered")

    new_user=User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password),
        role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router.post("/login", response_model=Token, status_code=status.HTTP_200_OK)
def login_user(user: UserLogin, db:Session=Depends(get_db)):
    user_login=db.query(User).filter(User.email==user.email).first()

    if user_login is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Email or Password")
    
    if not verify_password(user.password, user_login.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Email or Password")
    
    token=create_token({"user_id" : user_login.id, "role": user_login.role})

    return {"access_token": token, "token_type": "bearer"}


@router.get("/profile", response_model=UserResponse)
def get_profile(current_user: User = Depends(get_current_user)):
    return current_user


@router.get("/users", response_model=list[UserResponse])
def get_users(current_user:User=Depends(admin_only), db:Session=Depends(get_db)):

    users=db.query(User).all()

    return users