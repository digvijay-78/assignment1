import mysql.connector
class Database:
    def connect(self):
        connection=mysql.connector.connect(
            host="localhost",
            user="root",
            password="Digvijay@12",
            database="batch19",
            autocommit=True,
        )
        return connection

    