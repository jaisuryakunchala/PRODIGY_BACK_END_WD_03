from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from jose import jwt, JWTError  
from fastapi.security import OAuth2PasswordBearer
from app.database import Base, engine, get_db
from app import models, schemas, auth
from app.dependencies import get_current_user



Base.metadata.create_all(bind=engine)

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

#  Get current user from token
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, auth.SECRET_KEY, algorithms=[auth.ALGORITHM])
        email: str = payload.get("sub")
        role: str = payload.get("role")
        user = db.query(models.User).filter(models.User.email == email).first()
        if user is None:
            raise HTTPException(status_code=401, detail="Invalid user")
        return {"user": user, "role": role}
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
# ---------------- REGISTER ----------------
@app.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    hashed_pw = auth.hash_password(user.password)
    new_user = models.User(
        name=user.name,
        email=user.email,
        password=hashed_pw,
        role=user.role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User registered"}


# ---------------- LOGIN ----------------
@app.post("/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()

    if not db_user or not auth.verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = auth.create_access_token({
        "sub": db_user.email,
        "role": db_user.role
    })

    return {"access_token": token, "token_type": "bearer"}


# ---------------- PROFILE (PROTECTED) ----------------
@app.get("/profile")
def profile(current=Depends(get_current_user)):
    return {
        "message": f"Welcome {current['user'].name}",
        "role": current["role"]
    }


# ---------------- ADMIN ONLY ----------------
@app.get("/admin")
def admin_dashboard(current=Depends(get_current_user)):
    if current["role"] != "admin":
        raise HTTPException(status_code=403, detail="Admins only")
    return {"message": "Welcome Admin"}


# ---------------- OWNER ONLY ----------------
@app.get("/owner")
def owner_route(current=Depends(get_current_user)):
    if current["role"] != "owner":
        raise HTTPException(status_code=403, detail="Owners only")
    return {"message": "Owner Access Granted"}
