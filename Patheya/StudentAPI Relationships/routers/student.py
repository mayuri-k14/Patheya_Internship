from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from database import get_db
from models.student import Student
from models.course import Course
from schema.student import StudentCreate, StudentResponse


router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# CREATE-Add student
@router.post("/", response_model=StudentResponse, status_code=201)
def add_student(student: StudentCreate, db: Session = Depends(get_db)):

    new_student = Student(
        name=student.name,
        age=student.age
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# READ-Get all students
@router.get("/", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):

    statement = select(Student)
    students = db.scalars(statement).all()

    return students


# READ-Get student by ID
@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):

    student = db.get(Student, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# ENROLL-Add a course to a student
@router.post("/{student_id}/courses/{course_id}")
def enroll_course(
    student_id: int,
    course_id: int,
    db: Session = Depends(get_db)
):

    student = db.get(Student, student_id)
    course = db.get(Course, course_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    if course is None:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    if course in student.courses:
        raise HTTPException(
            status_code=400,
            detail="Student is already enrolled in this course"
        )

    student.courses.append(course)

    db.commit()

    return {
        "message": "Course enrolled successfully"
    }


# REMOVE ENROLLMENT
@router.delete("/{student_id}/courses/{course_id}")
def remove_course(
    student_id: int,
    course_id: int,
    db: Session = Depends(get_db)
):

    student = db.get(Student, student_id)
    course = db.get(Course, course_id)

    if student is None or course is None:
        raise HTTPException(
            status_code=404,
            detail="Student or course not found"
        )

    if course not in student.courses:
        raise HTTPException(
            status_code=404,
            detail="Enrollment not found"
        )

    student.courses.remove(course)

    db.commit()

    return {
        "message": "Course removed successfully"
    }