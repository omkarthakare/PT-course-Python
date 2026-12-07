from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import sqlalchemy
import model, schemas, crud
from employee_crud_notes.database import SessionLocal, engine

app = FastAPI()
model.Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/employees/", 
          response_model=schemas.EmployeeResponse)
def crete_employee(employee: schemas.EmployeeCreate, 
                    db: Session = Depends(get_db)):
    db_employee = crud.create_employee(db, employee)
    return db_employee
