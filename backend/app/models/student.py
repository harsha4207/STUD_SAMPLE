from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.models.base import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    dept = Column(String, nullable=False)
    hall_id = Column(String)
    seat_no = Column(String)

    user = relationship("User", backref="student_profile")
