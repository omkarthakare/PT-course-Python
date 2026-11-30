
try:
    num = int(input("Enter a number: "))
    result = 100/num
    print("The result is:", result)

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.") # if user enters 0

except ValueError:
    print("Error:Please enter a numeric value.") # if value is not numeric

except NameError:
    print("Error: Variable is not declared.") # for variable is not declared

finally:
    print("Execution completed.") # this block will always execute

