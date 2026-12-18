import mysql.connector

print("arree import ho gya")

conn = None
cursor = None

try:
    conn = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="orm_user",
        password="Anil@12345",
        database="batch18"
    )
    print("connection bhi establish ho gya----sun rahe ho")

    if conn.is_connected():
        print("connection established")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM employee04")
        employees = cursor.fetchall()

        # Loop directly through each row (tuple) in employees
        for emp in employees:
            for i in range(len(emp)):
                print(emp[i],end=" ")
            print() # Prints the whole tuple: (1, 'Anil', 'ay@gmail.com', 50000, 1)
            # Or access individual columns like: print(emp[0], emp[1], emp[2])

        print(f"Total {len(employees)} records fetched successfully")

except mysql.connector.Error as e:
    print("Database error:", e)
except Exception as e:
    print("Something went wrong:", e)

finally:
    # Always close cursor and connection
    if cursor:
        cursor.close()
    if conn and conn.is_connected():
        conn.close()
        print("Connection closed")