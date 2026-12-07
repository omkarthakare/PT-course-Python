from sqlalchemy.orm import Session
import model
import schemas

def create_employee(db: Session, employee: schemas.EmployeeCreate):
    db_employee = model.Employee(
        FirstName=employee.FirstName,
        Email=employee.Email,
        salary=employee.salary
    )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee


def get_employee(db: Session, employee_id: int):
    return db.query(model.Employee).filter(model.Employee.EmployeeID == employee_id).first()

def get_employee_by_id(db: Session, emp_id: int):
    return db.query(model.Employee).filter(model.Employee.EmployeeID == emp_id).first()

def update_employee(
        db: Session, employee_id: int, employee: schemas.EmployeeCreate):
    db_employee = db.query(model.Employee).filter(model.Employee.EmployeeID == employee_id).first()
    if db_employee:
               db_employee.FirstName = employee.FirstName
               db_employee.Email = employee.Email
               db_employee.salary = employee.salary

               db.commit()
               db.refresh(db_employee)

    return db_employee
