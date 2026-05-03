import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="mydb",
    user="data_user",
    password="Data@123",
    port="5432"
)

print("Connected successfully!")
conn.close()