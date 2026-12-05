import typing

def greet(user):
    return user

print("User name:",greet(123))
print(greet("abc"))

# from typeguard import typechecked

# @typechecked
# def greet(user: str) -> str:
#     return user

# print("users name =", greet(12))