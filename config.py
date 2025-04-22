import secrets 
import os
class Config:     
    DB_NAME = "projectdb"
    DB_USER = os.environ.get("DB_USER")
    DB_PASSWORD = os.environ.get("DB_PASSWORD")
    DB_HOST = "cspostgres.dawsoncollege.qc.ca"
    DB_PORT = "5432"

    SECRET_KEY=os.environ.get("SECRET_KEY", secrets.token_hex(24))
