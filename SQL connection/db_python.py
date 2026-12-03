import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Omkar123@",
        database = "employeedb"
    )
    if connection.is_connected():
        cursor = connection.cursor()
        print("Connected to MySQL")

        # 1 Done it can only run once cause after duplicate entry adding single row inn table
        # insert_query  = """INSERT INTO Employees
        #                    (FirstName, LastName, Email, Salary, Gender, DepartmentID)
        #                    VALUES ('Singh','Amit','amitB@gmail.com',50000,'M',1); """
        # cursor.execute(insert_query)
        # connection.commit()

        #2 printing the employee table 
        # cursor.execute("SELECT * from employees")
        # for row in cursor:
        #     print(row)

        # 3 Adding new row in dept table using values
        # insert_query = """INSERT INTO departments
        #                   (DepartmentID, DepartmentName,Location)
        #                   VALUES(%s,%s,%s)"""
        # values = ("7","Computer Engineering","Delhi")
        # cursor.execute(insert_query,values)
        # connection.commit()

        # 4 Adding Multiple Rows in dept
        # insert_query = """INSERT INTO departments
        #                   (DepartmentID, DepartmentName,Location)
        #                   VALUES(%s,%s,%s)"""
        
        # values = [("8","PR","Kharghar"),
        #           ("9","Social Media","Pune"),
        #           ("10","NGO","Bihar")]
        # cursor.executemany(insert_query,values)   # just change it to executemany
        # connection.commit()

        # 5 Update row
        # query = "UPDATE employees SET LastName = 'Khan' where EmployeeID = 4"
        # cursor.execute(query)
        # connection.commit()

        #  6 delete 
        # parent_query = "DELETE FROM employee_project WHERE EmployeeID = 1"
        # cursor.execute(parent_query)
        # connection.commit()
        # delete_query = "DELETE FROM employees WHERE FirstName = 'Rahul'"
        # cursor.execute(delete_query)
        # connection.commit()
        # for name that we added in python here that dont required parent query 

        # cursor.execute("SELECT * from employees")
        # for row in cursor:
        #     print(row)

        # 7 Fetch All
        # cursor.execute("SELECT * from departments")
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print(data)

        # 8 where Clause
        # query = "SELECT * from departments where Location = 'Delhi'"
        # cursor.execute(query)
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print(data)

        #  9 Order by Qurey
        # query = "SELECT * FROM Employees ORDER BY FirstName;"
        # cursor.execute(query)
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print(data)

        # 10 JOIN query
        query = """ select e.EmployeeID,
                    e.FirstName , e.LastName ,
                    p.ProjectID,
                    p.ProjectName
                    from employees e
                    join employee_project ep
                    on e.EmployeeID = ep.EmployeeID
                    join projects p
                    on p.ProjectID= ep.ProjectID;"""
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)


except Error as e :
    print(f"Error Occured : {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("DISCONNECTED to MySQL")


