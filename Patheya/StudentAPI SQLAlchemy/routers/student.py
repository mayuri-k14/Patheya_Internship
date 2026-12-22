
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from database import get_db
from models.student import Student
from schema.student import StudentCreate, StudentUpdate, StudentResponse


router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# 1. CREATE - Add student
@router.post("/", response_model=StudentResponse, status_code=201)
def add_student(student: StudentCreate, db: Session = Depends(get_db)):

    new_student = Student(
        name=student.name,
        age=student.age,
        course=student.course
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


# 2. READ - Get all students
@router.get("/", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):
    statement = select(Student)
    students = db.scalars(statement).all()
    return students


# 3. READ - Get student by ID
@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    statement = select(Student).where(Student.id == student_id)
    student = db.scalar(statement)
    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    return student


# 4. UPDATE - Update student
@router.put("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db)):
    statement = select(Student).where(Student.id == student_id)
    existing_student = db.scalar(statement)
    if existing_student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    existing_student.name = student.name
    existing_student.age = student.age
    existing_student.course = student.course

    db.commit()
    db.refresh(existing_student)
    return existing_student


# 5. DELETE - Delete student
@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    statement = select(Student).where(Student.id == student_id)
    student = db.scalar(statement)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(student)
    db.commit()
    return {
        "message": "Student deleted successfully"
    }