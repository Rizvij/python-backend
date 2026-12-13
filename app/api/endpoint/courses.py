from fastapi import APIRouter


router =APIRouter(prefix="/courses", tags=["courses"])

@router.get("/")
def get_courses():
    return {"message":"List of courses"}