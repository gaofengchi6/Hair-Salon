import secrets 
import os
class Config:     
    DATABASE_NAME = os.environ.get("DATABASE_NAME")
    DATABASE_HOST = os.environ.get("DATABASE_HOST")
    DATABASE_USER = os.environ.get("DATABASE_USER")
    DATABASE_PASSWORD = os.environ.get("DATABASE_PASSWORD")
    DB_PORT = os.environ.get("DB_PORT")
    SECRET_KEY=os.environ.get("SECRET_KEY", secrets.token_hex(24))


