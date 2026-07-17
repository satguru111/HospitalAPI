from fastapi import FastAPI

from app.database import engine, Base
from app.config import settings
from app import models

from app.routers import patient
from app.routers import auth
from app.routers import visit

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Hospital Management Backend"
)

app.include_router(patient.router, prefix="/patients", tags=["Patients"])
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(visit.router, prefix="/visits", tags=["Visits"])


@app.get("/")
def home():
    return {
        "message": settings.APP_NAME,
        "version": settings.APP_VERSION
    }


@app.get("/health")
def health():
    return {"status": "Healthy"}