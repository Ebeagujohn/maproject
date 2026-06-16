import sqlite3
conn = sqlite3.connect("database.db")
cursor  = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)''')
conn.commit()
conn.close()


name = str(input("Enter name: "))
age = int(input("Enter age: ")) 

conn = sqlite3.connect("database.db")
cursor  = conn.cursor()
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", (name, age))
conn.commit()
conn.close()
print("Data Inserted")

conn = sqlite3.connect("database.db")
cursor  = conn.cursor()
cursor.execute("SELECT * FROM users")
records = cursor.fetchall()
for i in records:
    print(i)

conn.commit()   
conn.close()
print("All Records")

conn = sqlite3.connect("database.db")
cursor  = conn.cursor()
cursor.execute("UPDATE users SET name = ?, age = ? WHERE id = ?", ("ade", 21, 2))
conn.commit()
conn.close()
print("Record Updated")

conn = sqlite3.connect("database.db")
cursor  = conn.cursor()
cursor.execute("DELETE FROM users WHERE id = 2")
conn.commit()
conn.close()
