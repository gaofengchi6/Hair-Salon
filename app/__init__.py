from flask import Flask, session
from config import Config

from models.database import db
from flask_login import LoginManager
from models.database import Database
from extensions import cache, jwt, login_manager

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'verysecretkey123456'
    app.config['JWT_SECRET_KEY'] = "JWT_SECRET_KEY"

    #db.run_sql_script('models/database.sql')

    
    app.config.from_object(Config)
    cache.init_app(app)
    jwt.init_app(app)


    

    from app.main.routes import main_bp
    from app.administration.routes import admin_bp
    # from app.api.routes import api_bp
    from app.appointment.routes import appoint_bp
    from app.user.routes import user_bp
    from app.user.user import User
    from app.report.routes import report_bp
    from app.api.routes import api_bp
    

    
    app.register_blueprint(main_bp)

    app.register_blueprint(admin_bp, url_prefix='/admin_bp')


    app.register_blueprint(appoint_bp, url_prefix='/appointment')

    app.register_blueprint(user_bp, url_prefix='/user')
    app.register_blueprint(report_bp, url_prefix='/professionals')
    app.register_blueprint(api_bp, url_prefix='/api')
    
    
    #login 
    login_manager.init_app(app)
    login_manager.login_view = 'user_bp.login'
    
    
    from app.user.user import User
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.get_by_id(user_id)
    
    
    

    return app