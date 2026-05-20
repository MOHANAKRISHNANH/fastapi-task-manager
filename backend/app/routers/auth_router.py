from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, schemas, auth, deps

router = APIRouter()

@router.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(deps.get_db)):
    hashed = auth.hash_password(user.password)
    new_user = models.User(email=user.email, hashed_password=hashed)
    db.add(new_user)
    db.commit()
    return {"msg": "User created"}

@router.post("/login")
def login(user: schemas.UserCreate, db: Session = Depends(deps.get_db)):
    db_user = db.query(models.User).filter_by(email=user.email).first()
    if not auth.verify_password(user.password, db_user.hashed_password):
        return {"error": "Invalid credentials"}
    token = auth.create_access_token({"sub": db_user.email})
    return {"access_token": token}