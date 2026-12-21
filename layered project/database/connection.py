import mysql.connector
from utils.constants import db_host,db_name,db_pass,db_user

class Database:
    def connect(self):
        connection=mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            database=db_name
            )
        return connection
    def create_database(self):
        connection=mysql.connector.connect(host=db_host,user=db_user,password=db_pass)
        cursor=connection.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS "+db_name)
        cursor.close()
        connection.close()
