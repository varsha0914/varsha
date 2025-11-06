#display record

import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="b6"
    )

mycursor=mydb.cursor()
mycursor.execute("select * from niraj")
myresult=mycursor.fetchall()
for i in myresult:
    print(i)
