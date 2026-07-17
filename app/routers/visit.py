from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
import app.crud as crud
import app.schemas as schemas

router = APIRouter()


@router.post("/", response_model=schemas.VisitResponse)
def create_visit(
        visit: schemas.VisitCreate,
        db: Session = Depends(get_db)
):
    return crud.create_visit(db, visit)


@router.get("/", response_model=list[schemas.VisitResponse])
def get_all_visits(
        db: Session = Depends(get_db)
):
    return crud.get_all_visits(db)


@router.get("/{patient_id}")
def get_patient_visits(
        patient_id: int,
        db: Session = Depends(get_db)
):
    return crud.get_visits_by_patient(
        db,
        patient_id
    )