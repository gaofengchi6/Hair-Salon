import secrets as s
import os

MINUTES=60
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
class Config:     
    # DB_NAME = os.environ.get("DB_NAME")
    DB_NAME = "projectdb"
    DB_USER = os.environ.get("DB_USER")
    DB_PASSWORD = os.environ.get("DB_PASSWORD")
    DB_HOST = "cspostgres.dawsoncollege.qc.ca"
    DB_PORT = "5432"

    CACHE_TYPE = "simple" #SimpleCache
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY", s.token_hex(32))
    JWT_ACCESS_TOKEN_EXPIRES = os.environ.get("JWT_ACCESS_TOKEN_EXPIRES", MINUTES * 10)
    SECRET_KEY=os.environ.get("SECRET_KEY", s.token_hex(24))
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'app', 'static', 'profile_images')
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
