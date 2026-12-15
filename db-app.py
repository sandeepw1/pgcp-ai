import os
import time
import mysql.connector
from mysql.connector import Error

def connect_and_setup():
    host = os.getenv("DB_HOST", "db")
    user = os.getenv("DB_USER", "root")
    password = os.getenv("DB_PASSWORD", "rootpassword")
    db_name = os.getenv("DB_NAME", "test_db")

    # Retry loop to wait for the MySQL container to be ready
    connection = None
    while connection is None:
        try:
            connection = mysql.connector.connect(
                host=host,
                user=user,
                password=password
            )
        except Error:
            print("Waiting for MySQL to start...")
            time.sleep(3)

    try:
        cursor = connection.cursor()

        # 1. Create Database
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        print(f"Database '{db_name}' created or already exists.")

        # 2. Switch to the Database
        cursor.execute(f"USE {db_name}")

        # 3. Create Table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
        cursor.execute(create_table_query)
        print("Table 'users' created or already exists.")

    except Error as e:
        print(f"Error: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            print("MySQL connection closed.")

if __name__ == "__main__":
    connect_and_setup()
