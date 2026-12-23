from pydantic import BaseModel, ConfigDict


class StudentCreate(BaseModel):
    name: str
    age: int


class CourseSummary(BaseModel):
    id: int
    course_name: str

    model_config = ConfigDict(from_attributes=True)


class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    courses: list[CourseSummary]

    model_config = ConfigDict(from_attributes=True)