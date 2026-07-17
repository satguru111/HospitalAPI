from pydantic import BaseModel,EmailStr
from typing import Optional


# ==========================================
# Patient Schemas
# ==========================================

class PatientBase(BaseModel):
    name: str
    age: int
    gender: str
    mobile: str
    address: str
    hb: float
    bp: str


class PatientCreate(PatientBase):
    pass


class PatientUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    gender: Optional[str] = None
    mobile: Optional[str] = None
    address: Optional[str] = None
    hb: Optional[float] = None
    bp: Optional[str] = None


class PatientResponse(PatientBase):
    id: int

    model_config = {
        "from_attributes": True
    }


# ==========================================
# Visit Schemas
# ==========================================

class VisitBase(BaseModel):
    patient_id: int
    visit_type: str
    remarks: str


class VisitCreate(VisitBase):
    pass


class VisitResponse(VisitBase):
    id: int

    model_config = {
        "from_attributes": True
    }


# ==========================================
# Login Schemas
# ==========================================

class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str




class UserCreate(BaseModel):
        name: str
        username: str
        email: EmailStr
        password: str
        role: str = "ANM"

    # ==========================================
    # User Response
    # ==========================================
class UserResponse(BaseModel):
        id: int
        name: str
        username: str
        email: EmailStr
        role: str
        is_active: str

        class Config:
            from_attributes = True

    # ==========================================
    # Login Request
    # ==========================================
class LoginRequest(BaseModel):
        username: str
        password: str

    # ==========================================
    # Login Response
    # ==========================================
class LoginResponse(BaseModel):
        message: str