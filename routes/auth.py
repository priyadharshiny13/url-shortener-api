from fastapi import APIRouter, HTTPException
from database import get_mysql
from models import UserCreate, UserLogin
from utils import hash_password, verify_password
import os, jwt
from datetime import datetime, timedelta

router = APIRouter()
SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey123")

def create_token(username: str):
    payload = {
        "sub": username,
        "exp": datetime.utcnow() + timedelta(hours=24)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")

@router.post("/register")
def register(user: UserCreate):
    db = get_mysql()
    cursor = db.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, username VARCHAR(100) UNIQUE, password VARCHAR(255))")
    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)",
                      (user.username, hash_password(user.password)))
        db.commit()
        return {"message": "User registered successfully"}
    except:
        raise HTTPException(status_code=400, detail="Username already exists")

@router.post("/login")
def login(user: UserLogin):
    db = get_mysql()
    cursor = db.cursor()
    cursor.execute("SELECT password FROM users WHERE username=%s", (user.username,))
    row = cursor.fetchone()
    if not row or not verify_password(user.password, row[0]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": create_token(user.username)}