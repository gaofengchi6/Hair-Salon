from flask import Blueprint
from . import routes 
admin_bp = Blueprint('administration', __name__, template_folder='templates')

