from pydantic import BaseModel

class StudentBase(BaseModel):
    name: str
    student_class: int

class StudentCreate(StudentBase):
    marks: int

class StudentUpdateMarks(BaseModel):
    marks: int

class StudentResponse(StudentBase):
    id: int
    marks: int

    class Config:
        from_attributes = True
