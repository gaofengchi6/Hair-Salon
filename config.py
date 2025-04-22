import secrets 
import os
class Config:     
    DB_NAME = "projectdb"
    DB_USER = "2233597"
    DB_PASSWORD = "randompwd"
    DB_HOST = "cspostgres.dawsoncollege.qc.ca"
    DB_PORT = "5432"

    SECRET_KEY=os.environ.get("SECRET_KEY", secrets.token_hex(24))
