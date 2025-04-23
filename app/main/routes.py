from flask import render_template
from app.user.user import User, db
from . import main_bp

@main_bp.route('/')
def home():
    return render_template('home.html')

@main_bp.errorhandler(404)
def page_not_found(e):
    message = getattr(e, 'description', 'error')
    return render_template('404.html', message=message), 404

@main_bp.route('/professionals')
def professionals():
    profs = db.get_profs_list()
    return render_template('professionals.html', profs=profs)