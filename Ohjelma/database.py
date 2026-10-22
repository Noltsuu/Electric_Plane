import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()
#########################################
#            Database yhteys            #
#########################################
def mysql_connection():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("host"),
            user=os.getenv("user"),
            database=os.getenv("database"),
            password=os.getenv("password")
        )
        # print("Database succefully connected")
        return connection

    except mysql.connector.Error as error:
        print("Database connection failed")
        print(error)
