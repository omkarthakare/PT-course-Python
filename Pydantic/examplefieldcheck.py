from pydantic import BaseModel, EmailStr, Field

class teacher(BaseModel):
    name: str = Field(min_length=3 , max_length=50)
    salary: float = Field(gt=0,lt=90000, description="Must be greater than zero")
    contact_email: EmailStr

item = teacher(
    name= "Sonal",
    salary= "123456",
    contact_email = "abc@gamail.com"
)

print(item)
print(item.model_dump())

