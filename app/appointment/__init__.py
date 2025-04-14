from flask import Blueprint
from . import routes 
appoint_bp = Blueprint('appoint', __name__, template_folder='templates')

