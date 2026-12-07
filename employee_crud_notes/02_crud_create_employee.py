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
