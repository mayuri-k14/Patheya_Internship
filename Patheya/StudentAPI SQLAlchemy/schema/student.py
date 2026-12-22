from pydantic import BaseModel, ConfigDict

#Common student fields
class StudentBase(BaseModel):

    name: str
    age: int
    course: str

#Create student
class StudentCreate(StudentBase):
    pass

#Update student
class StudentUpdate(StudentBase):
    pass

# Response student
class StudentResponse(StudentBase):
    id: int
    model_config = ConfigDict(from_attributes=True)