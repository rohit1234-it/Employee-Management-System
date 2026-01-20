import mysql.connector

def get_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Rohit12@",
            database="employees",
            auth_plugin="mysql_native_password"
        )
        return conn

    except mysql.connector.Error as err:
        print("Database Error:", err)
        return None
