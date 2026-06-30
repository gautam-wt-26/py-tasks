import time
import mysql.connector

conn = mysql.connector.connect(host="localhost", user="root", password="password", database="testdb")
cursor = conn.cursor()

# Before index
start = time.time()
cursor.execute("SELECT * FROM users WHERE email='test@gmail.com'")
cursor.fetchall()
print("Before index:", time.time() - start)

# Create index
cursor.execute("CREATE INDEX idx_email ON users(email)")

# After index
start = time.time()
cursor.execute("SELECT * FROM users WHERE email='test@gmail.com'")
cursor.fetchall()
print("After index:", time.time() - start)

conn.commit()
conn.close()