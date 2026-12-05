from pydantic import BaseModel , ValidationError

class User(BaseModel):
    id: int
    name : str  
    is_active : bool = 'true'   # even its is string pydantic convert into  TRue

user = User(id="49", name = "Virat") # id is string but it converted into int

print(user.id)
print(user.is_active)


try:
    User(id="abc",name="Neha")

except ValidationError as e:
    print(e)

