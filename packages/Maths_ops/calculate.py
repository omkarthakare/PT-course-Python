from .basic import add,sub
from .advance import mul,div

def calculate(a, b, operation):
    operations = {
        "addition": add,
        "substraction": sub,
        "multiplication": mul,
        "division": div,
    }
    if operation not in operations:
        raise ValueError(f"Unsupported operation: {operation}")
    return operations[operation](a, b)

    
# print("Addition using calculate:", calculate(10, 5, "addition"))
# print("Substraction using calculate:", calculate(10, 5, "substraction"))
# print("Multiplication using calculate:", calculate(10, 5, "multiplication"))
# print("Division using calculate:", calculate(10, 5, "division"))