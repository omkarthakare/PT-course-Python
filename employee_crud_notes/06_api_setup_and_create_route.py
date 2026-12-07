from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import model
import schemas
import crud
from database import SessionLocal, engine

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
def create_employee(employee: schemas.EmployeeCreate,
                    db: Session = Depends(get_db)):
    db_employee = crud.create_employee(db, employee)
    return db_employee
