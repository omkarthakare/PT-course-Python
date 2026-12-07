from sqlalchemy.orm import Session

try:
    from . import model
    from . import schemas
except ImportError:
    import model
    import schemas


def create_employee(db: Session, employee: schemas.EmployeeCreate):
    db_employee = model.Employee(
        FirstName=employee.FirstName,
        Email=employee.Email,
        salary=employee.salary,
    )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee


def get_employees(db: Session):
    return db.query(model.Employee).all()


def get_employee_by_id(db: Session, emp_id: int):
    return db.query(model.Employee).filter(
        model.Employee.EmployeeID == emp_id
    ).first()


def update_employee(
    db: Session,
    emp_id: int,
    employee: schemas.EmployeeCreate,
):
    db_employee = get_employee_by_id(db, emp_id)
    if db_employee is None:
        return None

    db_employee.FirstName = employee.FirstName
    db_employee.Email = employee.Email
    db_employee.salary = employee.salary

    db.commit()
    db.refresh(db_employee)
    return db_employee


def delete_employee(db: Session, emp_id: int):
    db_employee = get_employee_by_id(db, emp_id)
    if db_employee is not None:
        db.delete(db_employee)
        db.commit()
    return db_employee
