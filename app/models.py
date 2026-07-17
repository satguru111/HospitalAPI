from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import Date
from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from app.database import Base


class Patient(Base):

    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    age = Column(Integer)

    gender = Column(String)

    mobile = Column(String)

    address = Column(String)

    hb = Column(Float)

    bp = Column(String)

    created_at = Column(Date)


class Visit(Base):

    __tablename__ = "visits"

    id = Column(Integer, primary_key=True)

    patient_id = Column(Integer, ForeignKey("patients.id"))

    visit_type = Column(String)

    remarks = Column(String)

    patient = relationship("Patient")