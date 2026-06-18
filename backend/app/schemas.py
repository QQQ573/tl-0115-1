from pydantic import BaseModel, Field, field_validator
from datetime import date, datetime
from typing import Optional, List
import re


class StudentBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    gender: Optional[str] = None
    birth_date: date
    id_card: Optional[str] = None
    phone: Optional[str] = None
    has_allergy: bool = False
    allergy_items: Optional[str] = ""
    emergency_contact_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None

    @field_validator('allergy_items')
    @classmethod
    def validate_allergy_items(cls, v, info):
        has_allergy = info.data.get('has_allergy', False)
        if has_allergy:
            if not v or not v.strip():
                raise ValueError('有过敏史时必须填写具体过敏项')
            items = [item.strip() for item in v.split(',') if item.strip()]
            if len(items) < 1:
                raise ValueError('过敏史至少需要填写一项')
        return v


class StudentCreate(StudentBase):
    pass


class StudentUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    id_card: Optional[str] = None
    phone: Optional[str] = None
    has_allergy: Optional[bool] = None
    allergy_items: Optional[str] = None
    emergency_contact_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None


class Student(StudentBase):
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class StudentWithAge(Student):
    age: int


class StudentListResponse(BaseModel):
    total: int
    page: int
    page_size: int
    items: List[StudentWithAge]


class CampBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    camp_type: str = Field(..., min_length=1, max_length=50)
    start_date: date
    end_date: date
    age_min: int = Field(default=6, ge=0)
    age_max: int = Field(default=18, ge=0)
    capacity: int = Field(default=50, ge=1)
    description: Optional[str] = None


class CampCreate(CampBase):
    pass


class CampUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    camp_type: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    age_min: Optional[int] = None
    age_max: Optional[int] = None
    capacity: Optional[int] = None
    description: Optional[str] = None


class Camp(CampBase):
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class CampListResponse(BaseModel):
    total: int
    page: int
    page_size: int
    items: List[Camp]


class EnrollmentBase(BaseModel):
    student_id: int
    camp_id: int
    enrollment_date: date
    payment_status: str = "unpaid"
    health_declaration: Optional[str] = None
    notes: Optional[str] = None


class EnrollmentCreate(EnrollmentBase):
    pass


class EnrollmentUpdate(BaseModel):
    student_id: Optional[int] = None
    camp_id: Optional[int] = None
    enrollment_date: Optional[date] = None
    payment_status: Optional[str] = None
    health_declaration: Optional[str] = None
    health_declaration_file: Optional[str] = None
    notes: Optional[str] = None


class Enrollment(EnrollmentBase):
    id: int
    health_declaration_file: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    student: Optional[Student] = None
    camp: Optional[Camp] = None

    class Config:
        from_attributes = True


class EnrollmentListResponse(BaseModel):
    total: int
    page: int
    page_size: int
    items: List[Enrollment]
