#update records

import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="b6"
    )

mycursor=mydb.cursor()
sql="update niraj SET name='Jayraj' WHERE name='Milan'"
mycursor.execute(sql)
print("record is updated....")
mydb.commit()
print(mycursor.rowcount,"record's is updated")

