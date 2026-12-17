from fastapi import APIRouter, HTTPException
from models.student import Student

router = APIRouter()

students = []

# GET - Display All Students
@router.get("/student")
def get_students():
    return students


# GET - Display Single Student
@router.get("/student/{student_id}")
def get_student(student_id: int):

    for s in students:
        if s["id"] == student_id:
            return s

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

# POST - Add Student
@router.post("/student")
def add_student(stud: Student):

    student_id = len(students) + 1

    student_data = {
        "id": student_id,
        "name": stud.name,
        "age": stud.age,
        "course": stud.course
    }

    students.append(student_data)

    return {
        "message": "Student added successfully",
        "student": student_data
    }


# PUT - Update Student
@router.put("/student/{student_id}")
def update_student(student_id: int, stud: Student):

    for s in students:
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


# DELETE - Delete Student
@router.delete("/student/{student_id}")
def delete_student(student_id: int):

    for s in students:
        if s["id"] == student_id:

            students.remove(s)

            return {
                "message": "Student deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )