from fastapi import APIRouter, HTTPException
from database import get_mysql, get_redis
from models import URLCreate
from utils import generate_short_code

router = APIRouter()
BASE_URL = "http://localhost:8000"

@router.post("/shorten")
def shorten_url(url: URLCreate):
    short_code = url.custom_code if url.custom_code else generate_short_code()
    r = get_redis()
    if r.get(short_code):
        raise HTTPException(status_code=400, detail="Short code already exists")
    r.set(short_code, url.original_url)
    db = get_mysql()
    cursor = db.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS urls 
        (id INT AUTO_INCREMENT PRIMARY KEY, 
        short_code VARCHAR(20) UNIQUE, 
        original_url TEXT, 
        click_count INT DEFAULT 0)""")
    cursor.execute("INSERT INTO urls (short_code, original_url) VALUES (%s, %s)",
                  (short_code, url.original_url))
    db.commit()
    return {
        "short_code": short_code,
        "original_url": url.original_url,
        "short_url": f"{BASE_URL}/{short_code}"
    }

@router.get("/{short_code}")
def redirect_url(short_code: str):
    r = get_redis()
    original_url = r.get(short_code)
    if not original_url:
        db = get_mysql()
        cursor = db.cursor()
        cursor.execute("SELECT original_url FROM urls WHERE short_code=%s", (short_code,))
        row = cursor.fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="URL not found")
        original_url = row[0]
    db = get_mysql()
    cursor = db.cursor()
    cursor.execute("UPDATE urls SET click_count=click_count+1 WHERE short_code=%s", (short_code,))
    db.commit()
    return {"redirect_to": original_url}