from database import Base
from sqlalchemy import Column, Float, Integer, String


class Employee(Base):
    __tablename__ = "employees"

    EmployeeID = Column(Integer,primary_key=True)
    FirstName = Column(String(50))
    Email = Column(String(50),unique=True)
    Salary = Column(Float)
