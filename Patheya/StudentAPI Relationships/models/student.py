
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column,relationship

from database import Base
from models.association import student_courses

class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(Integer,primary_key=True,index=True)

    name: Mapped[str] = mapped_column(String(100),nullable=False)

    age: Mapped[int] = mapped_column(Integer,nullable=False)

    courses: Mapped[list["Course"]] = relationship(secondary=student_courses,back_populates="students")
