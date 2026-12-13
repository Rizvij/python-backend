from fastapi import APIRouter
from api.endpoint import students , courses

api_router =APIRouter(prefix="/api")

api_router.include_router(students.router)
api_router.include_router(courses.router)