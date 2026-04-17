import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Kalpana Singh@23jan",
        database="spam_db"
    )
