import secrets 
import os
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
class Config:     
    # DB_NAME = os.environ.get("DB_NAME")
    DB_USER = "2233597"
    DB_PASSWORD = "randompwd"
    DB_NAME = "projectdb"
    # DB_USER = os.environ.get("DB_USER")
    # DB_PASSWORD = os.environ.get("DB_PASSWORD")
    DB_HOST = "cspostgres.dawsoncollege.qc.ca"
    DB_PORT = "5432"

    SECRET_KEY=os.environ.get("SECRET_KEY", secrets.token_hex(24))
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'app', 'static', 'profile_images')
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
