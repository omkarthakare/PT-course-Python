@app.get("/employees/", response_model=list[schemas.EmployeeResponse])
def get_employees(
    db: Session = Depends(get_db)
):
    return crud.get_employees(db)


@app.get("/employees/{emp_id}", response_model=schemas.EmployeeResponse)
def get_employee(emp_id: int,
                 db: Session = Depends(get_db)):

    employee = crud.get_employee_by_id(db, emp_id)

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )
