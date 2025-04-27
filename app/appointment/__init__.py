from flask import Blueprint
appoint_bp = Blueprint('appoint_bp', __name__, template_folder='templates')
from . import routes 