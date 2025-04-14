from flask import Blueprint
from app.administration.forms import AdminForm 
admin_bp = Blueprint('administration', __name__, template_folder='templates')

