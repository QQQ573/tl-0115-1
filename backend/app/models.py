from sqlalchemy import Column, Integer, String, Date, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    gender = Column(String(10))
    birth_date = Column(Date, nullable=False)
    id_card = Column(String(50), unique=True, index=True)
    phone = Column(String(20))
    has_allergy = Column(Boolean, default=False)
    allergy_items = Column(Text, default="")
    emergency_contact_name = Column(String(100))
    emergency_contact_phone = Column(String(20))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    deleted_at = Column(DateTime(timezone=True))

    enrollments = relationship("Enrollment", back_populates="student")


class Camp(Base):
    __tablename__ = "camps"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    camp_type = Column(String(50), nullable=False, index=True)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    age_min = Column(Integer, default=6)
    age_max = Column(Integer, default=18)
    capacity = Column(Integer, default=50)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    deleted_at = Column(DateTime(timezone=True))

    enrollments = relationship("Enrollment", back_populates="camp")


class Enrollment(Base):
    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    camp_id = Column(Integer, ForeignKey("camps.id"), nullable=False)
    enrollment_date = Column(Date, nullable=False)
    payment_status = Column(String(20), default="unpaid", index=True)
    health_declaration = Column(Text)
    health_declaration_file = Column(String(500))
    notes = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    deleted_at = Column(DateTime(timezone=True))

    student = relationship("Student", back_populates="enrollments")
    camp = relationship("Camp", back_populates="enrollments")
