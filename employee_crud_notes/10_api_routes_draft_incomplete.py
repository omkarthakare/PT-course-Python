from fastapi import FastAPI,Depends,HTTPException
# from sqlalchemy.orm import Session
import sqlalchemy
import models
import schemas
import crud
from database import engine,SessionLocal

app  = FastAPI()
models.Base.metadata.crete_all(bind=engine)

def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

    @app.post("/employees/",
              response_model=schemas.EmployeeResponse)
    def create_employee(
        employee: schemas.EmployeeCreate,
        db:Session = Depends(get_db)):
        return crud.create_employee(db, employee)

    @app.get("/employee/",
             response_model=list[schemas.EmpolyeeResponse])
    def get_employees(
        db: Session = Depends(get_db)):
         return crud.get_employees(db)

    @app.get("/employee/",
               response_model=list[schemas.EmpolyeeResponse])
    def  get_employee(emp_id:int,
                      db: Session = Depends(get_db)):

        employee = crud.get_employee_by_id(db,emp_id)

        if not employee:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        return employee

    @app.put
