from schemas.student import StudentCreate ,StudentUpdate


def get_students(student: StudentCreate):
    return {"message": "student created by student_services"}