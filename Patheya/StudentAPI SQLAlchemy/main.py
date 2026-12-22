
from fastapi import FastAPI

from database import Base, engine
from models import student, course
from routers import student as student_router

app = FastAPI(
    title="Student Management API",
    version="1.0"
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Register Student CRUD routes
app.include_router(student_router.router)


@app.get("/")
def home():
    return {"message": "Student SQLAlchemy API Running"}
