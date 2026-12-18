import mysql.connector

class Database:
    def getConnection(self):
        conn = mysql.connector.connect(
        host = "localhost",
        user = "orm_user",
        password = "Anil@12345",
        database = "batch18"
        )
        return conn
