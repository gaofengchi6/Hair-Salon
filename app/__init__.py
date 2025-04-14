from flask import Flask 
from app.config import Config
def create_app():
    app = Flask(__name__)
    
    app.config.from_object(Config)
    from app.main.routes import main_bp
    from app.administration.routes import admin_bp
    from app.api.routes import api_bp
    from app.appointment.routes import appoint_bp
    from app.report.routes import report_bp
    from app.user.routes import user_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(appoint_bp)
    app.register_blueprint(report_bp)
    app.register_blueprint(user_bp)

    return app 