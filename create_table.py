#create table

import mysql.connector

niraj=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="b6"
    )

milan=niraj.cursor()
milan.execute("CREATE TABLE niraj(name VARCHAR(255),address VARCHAR(255))")
print("table is created......")
