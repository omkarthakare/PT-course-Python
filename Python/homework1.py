# 1 create a student dictionary to store a student details

student = {
    "Name": "Rahul",
    "Age": 20,
    "Branch": "Computer Engineering"
}

print("Student Dictionary:", student)
print("Student Age:", student["Age"])

# 2. Create a dictionary named products with the following data:
# 		'Laptop': 50000,
# 		'Mouse': 500,
# 		'Keyboard': 1000
# 		i) display the price of Mouse.
# 		ii) update price of keyboard to 1200

products = {
    'Laptop': 50000,
    'Mouse': 500,
    'Keyboard': 1000
}

print("Price of Mouse:", products['Mouse'])
products["keyboard"] = 1200

# 3.Write a function calculate_grade() that accepts marks and returns:

# 	A for marks >= 90
# 	B for marks >= 75
# 	C for marks >= 50
# 	F for marks < 50

def calculate_grade(marks):
    if marks >= 90:
        return 'A'
    elif marks >= 75:
        return 'B'
    elif marks >= 50:
        return 'C'
    else:
        return 'F'

print(calculate_grade(85))  # Example usage
	
# 4. Write a function reverse_number() that accepts an integer and returns the reversed number.
def reverse_number(n):
    return int(str(n)[::-1])

a = int(input("Enter a number to reverse: "))
reversed_num = reverse_number(a)
print("Reversed Number:", reversed_num)

