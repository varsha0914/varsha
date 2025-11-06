#insert into table

import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="b6"
    )

my_cursor=mydb.cursor()
sql=("insert into niraj (name,address) VALUES(%s,%s)")
val=("harshu","surat")
my_cursor.execute(sql,val)
print("insrted")
mydb.commit()
my_cursor.close()
mydb.close()
