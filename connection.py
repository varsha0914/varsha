#database connection

import mysql.connector

niraj=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="b6"
    )

if niraj.is_connected():
    print("connection established...............")
else:
    print("connection is not connected.............")
