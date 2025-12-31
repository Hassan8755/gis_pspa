import mysql.connector
import os

DB_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "localhost"),
    "user": os.getenv("MYSQL_USER", "root"),
    "password": os.getenv("MYSQL_PASSWORD", ""),
    "database": os.getenv("MYSQL_DB", "gis_saafpani"),
    "auth_plugin": "mysql_native_password"
}

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)
