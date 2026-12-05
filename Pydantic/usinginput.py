from pydantic import BaseModel, EmailStr, Field

class student_registration(BaseModel):
    name: str = Field(min_length=3 , max_length=30)
    age: int = Field(gte=18, description="Must be greater than or equal to 18")
    contact_email: EmailStr

item = student_registration(
    name= input("Enter name:"),
    age= int(input("Enter age:")),
    contact_email = input("Enter email:")
)

print(item)
print(item.model_dump())



