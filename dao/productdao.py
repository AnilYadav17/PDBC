from db.db_config import getConnection

def getProducts():
    con = getConnection()
    cursor = con.cursor()
    try:
        cursor.execute("SELECT * FROM product")
        return cursor.fetchall()
    finally:
        cursor.close()
        con.close()