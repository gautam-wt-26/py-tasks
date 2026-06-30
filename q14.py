import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="testdb"
)

cursor = conn.cursor()

# Create procedure
cursor.execute("""
CREATE PROCEDURE GetUsersByAge(IN age_limit INT)
BEGIN
    SELECT * FROM users WHERE age > age_limit;
END
""")

# Call procedure
cursor.callproc("GetUsersByAge", [25])

for result in cursor.stored_results():
    print(result.fetchall())

conn.commit()
conn.close()