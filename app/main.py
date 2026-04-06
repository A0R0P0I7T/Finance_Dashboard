from fastapi import FastAPI
from app.routes import user, records, dashboard

app = FastAPI()

app.include_router(user.router, prefix="/api")
app.include_router(records.router, prefix="/api")
app.include_router(dashboard.router, prefix="/api")

@app.get("/")
def home():
    return {
        "message" : "Backend is working!"
    }
