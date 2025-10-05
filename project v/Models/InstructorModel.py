from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Instructor(Base):
    __tablename__ = "Instructor"

    ID = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    phone_number = Column(Text, nullable=False)
    password = Column(String(255), nullable=False)
    time = Column(
        DateTime, server_default=func.now(), nullable=False
    )  # Current timestamp
    user_name = Column(String(255), nullable=True)  # Nullable field
    student_file = Column(String(255), nullable=True)
    quiz_file = Column(String(255), nullable=True)
    question_number = Column(Integer, nullable=True)
    random = Column(Boolean, nullable=True)
    student_password = Column(String(255), nullable=True)

    def __repr__(self):
        return f"({self.ID},{self.name},{self.phone_number},{self.password},{self.time},{self.user_name},{self.student_file},{self.quiz_file},{self.question_number},{self.random},{self.student_password})"
