from pydantic import BaseModel , Field


class StudentCreate(BaseModel):
    #student_id: str =Field(description= "the id of student")
    name : str =Field(...,min_length=3, max_length=50, description="the name of student")
    age : int = Field(...,ge=16, le=100, description="age of student")
    course_id : str =Field(...,description="The Id of course")


class StudentUpdate(BaseModel):
    #student_id: str =Field(description= "the id of student")
    name : str =Field(min_length=3, max_length=50, description="the name of student")
    age : int = Field(ge=16, le=100, description="age of student")
    course_id : str =Field(description="The Id of course")

