from datetime import datetime
from sqlalchemy import Column, DateTime, Integer, String, Text

from app.models.base import Base


class Exam(Base):
    __tablename__ = "exams"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    dept_a_csv = Column(Text, nullable=True)
    dept_b_csv = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
