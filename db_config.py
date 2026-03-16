import mysql.connector
import os

DB_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "127.0.0.1"),
    "port": int(os.getenv("MYSQL_PORT", 3306)),
    "user": os.getenv("MYSQL_USER", "root"),
    "password": os.getenv("MYSQL_PASSWORD", "root"),
    "database": os.getenv("MYSQL_DB", "gis_pspa"),
    "charset": "utf8",
    "use_unicode": True,
    "auth_plugin": "mysql_native_password"
}

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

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