from fastapi import APIRouter, HTTPException
from database import get_mysql

router = APIRouter()

@router.get("/{short_code}")
def get_analytics(short_code: str):
    db = get_mysql()
    cursor = db.cursor()
    cursor.execute(
        "SELECT short_code, original_url, click_count FROM urls WHERE short_code=%s",
        (short_code,)
    )
    row = cursor.fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="URL not found")
    return {
        "short_code": row[0],
        "original_url": row[1],
        "total_clicks": row[2]
    }

@router.get("/")
def get_all_analytics():
    db = get_mysql()
    cursor = db.cursor()
    cursor.execute("SELECT short_code, original_url, click_count FROM urls ORDER BY click_count DESC")
    rows = cursor.fetchall()
    return [
        {"short_code": r[0], "original_url": r[1], "total_clicks": r[2]}
        for r in rows
    ]