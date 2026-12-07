from pydantic import BaseModel


class EmployeeCreate(BaseModel):
    FirstName: str
    Email: str
    salary: float


class EmployeeResponse(EmployeeCreate):
    EmployeeID: int

    model_config = {"from_attributes": True}
