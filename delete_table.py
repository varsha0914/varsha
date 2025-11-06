#delete table

import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="b6"
    )

mycursor=mydb.cursor()
sql="delete from niraj where name='Jayraj'"
mycursor.execute(sql)
mydb.commit()
print(mycursor.rowcount,"record's is deleted")
