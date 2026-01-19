from fastapi import APIRouter, Header, HTTPException
from typing import List
from src.schemas.student import StudentCreate, StudentUpdateMarks, StudentResponse
from src.services.student_service import StudentService
from src.services.auth_service import AuthService

auth_service = AuthService()
student_service = StudentService(auth_service)

router = APIRouter(prefix="/students", tags=["Students"])

@router.get("/", response_model=List[StudentResponse])
def list_students(token: str = Header(...)):
    try:
        return student_service.get_all_students(token)
    except PermissionError:
        raise HTTPException(status_code=401, detail="Unauthorized")

@router.post("/", response_model=StudentResponse)
def create_student(student: StudentCreate, token: str = Header(...)):
    try:
        return student_service.add_student(token, student)
    except PermissionError:
        raise HTTPException(status_code=401, detail="Unauthorized")

@router.put("/{student_id}/marks", response_model=StudentResponse)
def update_student_marks(student_id: int, marks: StudentUpdateMarks, token: str = Header(...)):
    try:
        updated_student = student_service.update_marks(token, student_id, marks.marks)
        if not updated_student:
            raise HTTPException(status_code=404, detail="Student not found")
        return updated_student
    except PermissionError:
        raise HTTPException(status_code=401, detail="Unauthorized")

@router.delete("/{student_id}")
def delete_student(student_id: int, token: str = Header(...)):
    try:
        deleted = student_service.delete_student(token, student_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Student not found")
        return {"detail": "Student deleted successfully"}
    except PermissionError:
        raise HTTPException(status_code=401, detail="Unauthorized")
