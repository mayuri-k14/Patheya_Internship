
from fastapi import APIRouter, HTTPException

from database import get_connection
from models.student import Student

router = APIRouter()


# 1. POST - Add a student
@router.post("/student")
def add_student(student: Student):

    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute(
                "INSERT INTO students (name, age, course) VALUES (%s, %s, %s) RETURNING id, name, age, course",
                (student.name, student.age, student.course)
            )

            new_student = cur.fetchone()

    return {
        "message": "Student added successfully",
        "student": new_student
    }


# 2. GET - Display all students
@router.get("/student")
def get_students():

    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute("SELECT * FROM students ORDER BY id")

            records = cur.fetchall()

    return records


# 3. GET - Display one student
@router.get("/student/{student_id}")
def get_student(student_id: int):

    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute(
                "SELECT * FROM students WHERE id = %s",
                (student_id,)
            )

            student = cur.fetchone()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# 4. PUT - Update student details
@router.put("/student/{student_id}")
def update_student(student_id: int, student: Student):

    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute(
                "UPDATE students SET name = %s, age = %s, course = %s WHERE id = %s RETURNING id, name, age, course",
                (student.name, student.age, student.course, student_id)
            )

            updated_student = cur.fetchone()

    if updated_student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student updated successfully",
        "student": updated_student
    }


# 5. DELETE - Delete a student
@router.delete("/student/{student_id}")
def delete_student(student_id: int):

    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute(
                "DELETE FROM students WHERE id = %s RETURNING id",
                (student_id,)
            )

            deleted_student = cur.fetchone()

    if deleted_student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully"
    }
