import secrets 
import os
class Config:     
    DB_NAME = "projectdb_2231817"
    DB_USER = "2231817"
    DB_PASSWORD = "serverprog1"
    DB_HOST = "cspostgres.dawsoncollege.qc.ca"
    DB_PORT = "5432"

    SECRET_KEY=os.environ.get("SECRET_KEY", secrets.token_hex(24))
