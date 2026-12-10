from sqlalchemy.orm import Session
import model, schemas

# Create Employee
def create_employee(db: Session, employee: schemas.EmployeeCreate):
    db_employee = model.Employee(
        FirstName=employee.FirstName,
        Email=employee.Email,
        Salary=employee.Salary
    )

    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)

    return db_employee


# Get all Employees
def get_employees(db: Session):
    return db.query(model.Employee).all()


# Get Employee by ID
def get_employee_by_id(db: Session, emp_id: int):
    return db.query(model.Employee).filter(
        model.Employee.EmployeeID == emp_id
    ).first()


# Update Employee
def update_employee(
    db: Session,
    emp_id: int,
    employee: schemas.EmployeeCreate
):
    db_employee = db.query(model.Employee).filter(
        model.Employee.EmployeeID == emp_id
    ).first()

    if db_employee is None:
        return None

    db_employee.FirstName = employee.FirstName
    db_employee.Email = employee.Email
    db_employee.Salary = employee.Salary

    db.commit()
    db.refresh(db_employee)

    return db_employee

def delete_employee(db: Session, emp_id: int):
    db_employee = db.query(model.Employee).filter(
        model.Employee.EmployeeID == emp_id
    ).first()

    if db_employee:
     db.delete(db_employee)
     db.commit()
    return db_employee
