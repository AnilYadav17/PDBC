from db.db_config import Database

d1 = Database()
conn1 = d1.getConnection()

cursor = conn1.cursor()
