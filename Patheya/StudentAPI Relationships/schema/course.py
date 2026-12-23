from pydantic import BaseModel, ConfigDict


# Request schema
class CourseCreate(BaseModel):
    course_name: str
    duration: str


# Student information inside Course response
class StudentSummary(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)


# Response schema
class CourseResponse(BaseModel):
    id: int
    course_name: str
    duration: str
    students: list[StudentSummary]

    model_config = ConfigDict(from_attributes=True)