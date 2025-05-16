from flask_caching import Cache
from flask_login import LoginManager
from flask_jwt_extended import JWTManager

cache = Cache()
login_manager = LoginManager()
jwt = JWTManager()