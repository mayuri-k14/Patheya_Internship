from fastapi import FastAPI

from database import Base, engine

from models import student, course, association

from routers import student as student_router
from routers import course as course_router


app = FastAPI(
    title="Student Course Management API",
    version="1.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(student_router.router)
app.include_router(course_router.router)


@app.get("/")
def home():
    return {
        "message": "Student Course Management API is running!"
    }