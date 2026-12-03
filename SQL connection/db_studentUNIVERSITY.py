import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Omkar123@",
        database = "university_db"
    )
    if connection.is_connected():
        cursor = connection.cursor()
        print("Connected to MySQL")

        # 1 insert
        # query = """ INSERT INTO Students (stu_id, stu_name, gender, city, dept_id, admission_year)
        #             VALUES
        #             (116, 'Amit Singh', 'Male', 'Bihar', 1, 2006);"""
        # cursor.execute(query)
        # connection.commit()

        # # delete
        # parent_query = "Delete from enrollments where stu_id "
        # cursor.execute(parent_query)
        # connection.commit()
        # query = "Delete from Students where stu_id = 115"
        # cursor.execute(query)
        # connection.commit()

        # update
        # query = """update Students set stu_id = 115 where stu_name = 'Amit Singh'"""
        # cursor.execute(query)
        # connection.commit()

        #fetchall
        # cursor.execute("select* from Students")
        # result = cursor.fetchall()
        # for data in result:
        #     print(data)


        # where
        query = "Select * from Students where city ='Bihar'"
        cursor.execute(query)
        for data in cursor:
            print(data)
        connection.commit()

        # cursor.execute("select * from Students")
        # for data in cursor:
        #     print(data)


except Error as e :
    print(f"Error Occured : {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("DISCONNECTED to MySQL")