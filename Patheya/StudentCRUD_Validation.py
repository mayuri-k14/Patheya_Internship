
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app=FastAPI()


class Student(BaseModel):
    name:str=Field(min_length=3)
    age:int=Field(ge=1, le=100)
    course:str=Field(min_length=2)


student=[]

# GET-Display All Students
@app.get("/student")
def get_student():
    return student


# GET-Display Single Student
@app.get("/student/{student_id}")
def display_student(student_id: int):

    for s in student:
        if s["id"]==student_id:
            return s

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


#POST-Add Student
@app.post("/student")
def add_student(stud: Student):

    student_id=len(student)+1

    student_data={
        "id": student_id,
        "name": stud.name,
        "age": stud.age,
        "course": stud.course
    }

    student.append(student_data)

    return {
        "message": "Student added successfully",
        "student": student_data
    }



# PUT-Update Student
@app.put("/student/{student_id}")
def update_student(student_id: int,stud: Student):

    for s in student:
        if s["id"] == student_id:
            s["name"] = stud.name
            s["age"] = stud.age
            s["course"] = stud.course

            return {
                "message": "Student updated successfully",
                "student": s
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# DELETE-Delete Student
@app.delete("/student/{student_id}")
def delete_student(student_id: int):

    for s in student:
        if s["id"] == student_id:
            student.remove(s)

            return {
                "message":"Student deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
