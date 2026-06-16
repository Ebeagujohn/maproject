import sqlite3

from sqlite3 import Error

DB_NAME = "company.db"

def create_connection():

    """Create a database connection"""

    try:

        conn = sqlite3.connect(DB_NAME)

        return conn

    except Error as e:

        print(f"Error: {e}")

        return None


def create_table(conn):

    """Exercise 1: Create staff table"""

    sql = """

    CREATE TABLE IF NOT EXISTS staff (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT NOT NULL,

        salary REAL NOT NULL

    );

    """

    try:

        cursor = conn.cursor()

        cursor.execute(sql)

        print("Table 'staff' created successfully ✅")

    except Error as e:

        print(f"Error creating table: {e}")


def insert_staff(conn, name, salary):

    """Exercise 2: Insert staff record"""

    sql = "INSERT INTO staff(name, salary) VALUES(?,?)"

    try:

        cursor = conn.cursor()

        cursor.execute(sql, (name, salary))

        conn.commit()

        print(f"Inserted: {name} - ₦{salary}")

    except Error as e:

        print(f"Error inserting: {e}")

def display_all_staff(conn):

    """Exercise 3: Display all staff records"""

    sql = "SELECT * FROM staff"

    try:

        cursor = conn.cursor()

        cursor.execute(sql)

        rows = cursor.fetchall()


        print("\n--- Staff Records ---")

        for row in rows:

            print(f"ID: {row[0]} | Name: {row[1]} | Salary: ₦{row[2]}")

        print("---------------------\n")

    except Error as e:

        print(f"Error displaying: {e}")



def update_salary(conn, staff_id, new_salary):

    """Exercise 4: Update staff salary"""

    sql = "UPDATE staff SET salary =? WHERE id =?"

    try:

        cursor = conn.cursor()

        cursor.execute(sql, (new_salary, staff_id))

        conn.commit()

        if cursor.rowcount > 0:

            print(f"Staff ID {staff_id} salary updated to ₦{new_salary} ✅")

        else:

            print(f"No staff found with ID {staff_id}")

    except Error as e:

        print(f"Error updating: {e}")



def delete_staff(conn, staff_id):

    """Exercise 5: Delete staff record"""

    sql = "DELETE FROM staff WHERE id =?"

    try:

        cursor = conn.cursor()

        cursor.execute(sql, (staff_id,))

        conn.commit()

        if cursor.rowcount > 0:

            print(f"Staff ID {staff_id} deleted ✅")

        else:

            print(f"No staff found with ID {staff_id}")

    except Error as e:

        print(f"Error deleting: {e}")



# Main program - runs all exercises

if __name__ == "__main__":

    conn = create_connection()



    if conn:

        # Exercise 1: Create table

        create_table(conn)



        # Exercise 2: Insert 3 staff records

        insert_staff(conn, "Aisha Bello", 150000)

        insert_staff(conn, "Musa Ibrahim", 200000)

        insert_staff(conn, "Fatima Yusuf", 180000)

    


        # Exercise 3: Display all

        display_all_staff(conn)



        # Exercise 4: Update salary of staff id 2

        update_salary(conn, 2, 220000)

        display_all_staff(conn)



        # Exercise 5: Delete staff id 1

        delete_staff(conn, 1)

        display_all_staff(conn)



        conn.close()



