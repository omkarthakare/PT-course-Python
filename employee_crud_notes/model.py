from sqlalchemy import Column, Float, Integer, String

try:
    from .database import Base
except ImportError:
    from database import Base


class Employee(Base):
    __tablename__ = "employees"

    EmployeeID = Column(Integer, primary_key=True)
    FirstName = Column(String(50))
    Email = Column(String(255), unique=True)
    salary = Column(Float)
