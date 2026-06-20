from fastapi import FastAPI
from routes import urls, analytics, auth

app = FastAPI(
    title="URL Shortener API",
    description="Production-grade URL Shortener with analytics",
    version="1.0.0"
)

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(urls.router, prefix="/urls", tags=["URLs"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])

@app.get("/")
def root():
    return {"message": "URL Shortener API is running"}