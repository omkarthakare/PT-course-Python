import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Omkar123@",
        
    )

    if connection.is_connected():
        cursor = connection.cursor()
        print("Connected to MYSQL")

        # Create Database
        # cursor.execute("create database demodropdb")
        # connection.commit()

        # # Use database
        cursor.execute("use demodropdb")
        connection.commit()

        # # create table
        # cursor.execute("""create table table1( 
        #                     ID int primary key,
        #                     name varchar(50)  NOT NULL UNIQUE,
        #                     Location VARCHAR(50)    )""")
        # connection.commit()

        #insert values
        # cursor.execute("""insert into table1 values
        #                     (1,'Dr Sharma','Delhi'),
        #                     (2,'Dr Patil','Mumbai'),
        #                     (3,'Dr Singh','Kharghar'),
        #                     (4,'Dr Verma','Mumbai');""")
        # connection.commit()

        #print table
        # cursor.execute("select * from table1")
        # for data in cursor:
        #     print(data)

        # Drop Table
        cursor.execute("Drop table table1")
        connection.commit()

        
except Error as e:
    print(f"Error Occured : {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Disconnected to MySQL")