# student_dict = {
#     "name": "Jonny Jonny",
#     "roll_number": 10,
#     "marks": 90,
#     "std": 9
# }
# # print(student_dict)
# student_dict["marks"] = 95 # updating the value of marks key

# # roll = student_dict["roll_number"]
# print(roll) # it will print the value of roll_number key

# print(student_dict.get("marks")) # it will print the value of marks key
# print(student_dict["marks"])

# student_dict["school"] = "ABC School" # adding new key-value pair in the dictionary
# print(student_dict)

# allkeys = student_dict.keys() # it will return all the keys of the dictionary
# print(allkeys)

# allvalues = student_dict.values() # it will return all the values of the dictionary
# print(allvalues)

# allitems = student_dict.items() # it will return all the key-value pairs of the dictionary  
# print(allitems)

# for key in student_dict: # it will print all the keys of the dictionary
#     print(key)

# for value in student_dict.values(): # it will print all the values of the dictionary
#     print(value)

# for key, value in student_dict.items(): # it will print all the key-value pairs of the dictionary
#     print(key, value)

employee_dict = {
    "id": 101,
    "name": "Jensen Huang",
    "department": "Engineering",
    "salary": 100000,
    "experience": 10
}

# 1 Add new key-value pair in the dictionary
employee_dict["joining_date"] = "2025"

# 2 print employees dept NameError
try:
    print(employee_dict["depart"])
except KeyError:
    print("Department not found")


# 3 print all keys one by one 
for key in employee_dict:
    print(key)

# 4 print all values one by one
for value in employee_dict.values():
    print(value)


