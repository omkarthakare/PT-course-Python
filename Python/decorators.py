# def deco_example(func):
#     def wrapper():
#         print("Before the function call.")
#         func()
#         print("After the function call.")
#     return wrapper


# @deco_example
# def greet():
#     print("Hello!")

# greet()

def changecase(func):
    def myinner():
        return func().upper()
    return myinner

def sayhello():
    return "hello"

@changecase
def other():
    return "other"

print(sayhello())
print(other())

