from fastapi import APIRouter
from schemas.student import StudentCreate,StudentUpdate

router =APIRouter(prefix="/students", tags=["students"])

@router.get("/")    
def get_students():
    return {"message":"List of students"}

@router.post("/")
def create_student(student:StudentCreate):
    return {"message":"student created successfully with validation"}