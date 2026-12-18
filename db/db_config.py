import mysql.connector

def getConnection():
    con = mysql.connector.connect(
        host="localhost",
        user="orm_user",
        password="Anil@12345",
        database="batch18"
    )
    return con


    