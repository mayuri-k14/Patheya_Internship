from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base
from models.association import student_courses


class Course(Base):

    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    course_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    duration: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    students: Mapped[list["Student"]] = relationship(
        secondary=student_courses,
        back_populates="courses"
    )