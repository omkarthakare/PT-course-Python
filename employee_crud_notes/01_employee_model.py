from sqlalchemy import Column, Integer, String, Float
from employee_crud_notes.database import Base

class Employee(Base):
    __tablename__ = "employees"

    EmployeeID = Column(Integer, primary_key=True)
    FirstName = Column(String(50))
    Email = Column(String(5),unique=True)
    salary = Column(Float)
