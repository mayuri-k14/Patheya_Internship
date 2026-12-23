from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from database import get_db
from models.course import Course
from schema.course import CourseCreate, CourseResponse


router = APIRouter(
    prefix="/courses",
    tags=["Courses"]
)


# CREATE - Add course
@router.post("/", response_model=CourseResponse, status_code=201)
def add_course(course: CourseCreate, db: Session = Depends(get_db)):

    new_course = Course(
        course_name=course.course_name,
        duration=course.duration
    )

    db.add(new_course)
    db.commit()
    db.refresh(new_course)

    return new_course


# READ - Get all courses
@router.get("/", response_model=list[CourseResponse])
def get_courses(db: Session = Depends(get_db)):

    statement = select(Course)
    courses = db.scalars(statement).all()

    return courses


# READ - Get course by ID
@router.get("/{course_id}", response_model=CourseResponse)
def get_course(course_id: int, db: Session = Depends(get_db)):

    course = db.get(Course, course_id)

    if course is None:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    return course


# DELETE - Delete course
@router.delete("/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db)):

    course = db.get(Course, course_id)

    if course is None:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    db.delete(course)
    db.commit()

    return {
        "message": "Course deleted successfully"
    }