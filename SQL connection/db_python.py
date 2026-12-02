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

        # 1 Done it can only run once cause after duplicate entry
        # insert_query = insert_query = """
        #                             INSERT INTO Employees
        #                             (FirstName, LastName, Email, Salary, Gender, DepartmentID)
        #                             VALUES ('Singh','Amit','amitB@gmail.com',50000,'M',1);
        #                             """
        # cursor.execute(insert_query)
        # connection.commit()

        #2
        cursor.execute("SELECT * from employees")
        for row in cursor:
            print(row)



except Error as e :
    print(f"Error Occured : {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Disconnected to MySQL")


