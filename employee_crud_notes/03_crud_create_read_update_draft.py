from sqlalchemy.orm import Session
import model
import schemas

def create_employee(db: Session,
                     employee: schemas.EmployeeCreate):

    db_employee = model.Employee(FirstName=employee.FirstName,
                                  Email=employee.Email,
                                  salary=employee.salary
                                  )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)

    return db_employee

def get_employees(db: Session):
    return db.query(model.Employee).all()

def get_employee_by_id(db: Session, employee_id: int):
    return db.query(model.Employee).filter(
        model.Employee.id == employee_id).first()

def update_employee(
        db: Session,
        emp_id: int,
        emplyee: schemas.EmployeeCreate
):

    db_employee = db.query()
