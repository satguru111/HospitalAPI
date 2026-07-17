from sqlalchemy.orm import Session

import app.models as models
import app.schemas as schemas


# ====================================
# Patient CRUD
# ====================================

def create_patient(db: Session, patient: schemas.PatientCreate):

    db_patient = models.Patient(
        name=patient.name,
        age=patient.age,
        gender=patient.gender,
        mobile=patient.mobile,
        address=patient.address,
        hb=patient.hb,
        bp=patient.bp
    )

    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)

    return db_patient


def get_all_patients(db: Session):

    return db.query(models.Patient).all()


def get_patient_by_id(db: Session, patient_id: int):

    return db.query(models.Patient).filter(
        models.Patient.id == patient_id
    ).first()


def update_patient(db: Session,
                   patient_id: int,
                   patient: schemas.PatientUpdate):

    db_patient = get_patient_by_id(db, patient_id)

    if not db_patient:
        return None

    update_data = patient.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_patient, key, value)

    db.commit()
    db.refresh(db_patient)

    return db_patient


def delete_patient(db: Session, patient_id: int):

    db_patient = get_patient_by_id(db, patient_id)

    if not db_patient:
        return False

    db.delete(db_patient)
    db.commit()

    return True


# ====================================
# Visit CRUD
# ====================================

def create_visit(db: Session,
                 visit: schemas.VisitCreate):

    db_visit = models.Visit(
        patient_id=visit.patient_id,
        visit_type=visit.visit_type,
        remarks=visit.remarks
    )

    db.add(db_visit)
    db.commit()
    db.refresh(db_visit)

    return db_visit


def get_all_visits(db: Session):

    return db.query(models.Visit).all()


def get_visits_by_patient(db: Session,
                          patient_id: int):

    return db.query(models.Visit).filter(
        models.Visit.patient_id == patient_id
    ).all()


def create_user(db: Session, user: schemas.UserCreate):

    db_user = models.User(
        name=user.name,
        username=user.username,
        email=user.email,
        password=user.password,
        role=user.role
    )

    db.add(db_user)

    db.commit()

    db.refresh(db_user)

    return db_user

def get_user_by_username(db: Session, username: str):

    return db.query(models.User).filter(
        models.User.username == username
    ).first()


def authenticate_user(
        db: Session,
        username: str,
        password: str):

    user = get_user_by_username(db, username)

    if not user:
        return None

    if user.password != password:
        return None

    return user