from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Admin(Base):
    __tablename__ = "Admin"

    ID = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    phone_number = Column(Integer, nullable=False)
    password = Column(String(255), nullable=False)
    time = Column(
        DateTime, server_default=func.now(), nullable=False
    )  # Current timestamp
    user_name = Column(String(30), nullable=False)

    def __repr__(self):
        return f"({self.ID},{self.name},{self.phone_number},{self.password},{self.time},{self.user_name})"
