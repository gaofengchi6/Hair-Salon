import secrets 
import os
class Config:     
    DB_NAME = "projectdb"
    DB_USER = "2233597"
    DB_PASSWORD = "randompwd"
    DB_HOST = "cspostgres.dawsoncollege.qc.ca"
    DB_PORT = "5432"

    SECRET_KEY=os.environ.get("SECRET_KEY", secrets.token_hex(24))
    UPLOAD_FOLDER = 'static/profile_images'
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
