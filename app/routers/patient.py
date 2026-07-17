from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
import app.crud as crud
import app.schemas as schemas

router = APIRouter()


@router.post("/", response_model=schemas.PatientResponse)
def register_patient(
        patient: schemas.PatientCreate,
        db: Session = Depends(get_db)
):
    return crud.create_patient(db, patient)


@router.get("/", response_model=list[schemas.PatientResponse])
def get_all_patients(
        db: Session = Depends(get_db)
):
    return crud.get_all_patients(db)


@router.get("/{patient_id}", response_model=schemas.PatientResponse)
def get_patient(
        patient_id: int,
        db: Session = Depends(get_db)
):
    patient = crud.get_patient_by_id(db, patient_id)

    if patient is None:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    return patient


@router.put("/{patient_id}", response_model=schemas.PatientResponse)
def update_patient(
        patient_id: int,
        patient: schemas.PatientUpdate,
        db: Session = Depends(get_db)
):
    updated = crud.update_patient(
        db,
        patient_id,
        patient
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    return updated


@router.delete("/{patient_id}")
def delete_patient(
        patient_id: int,
        db: Session = Depends(get_db)
):
    deleted = crud.delete_patient(
        db,
        patient_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    return {
        "message": "Patient deleted successfully"
    }