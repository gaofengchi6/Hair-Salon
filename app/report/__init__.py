from flask import Blueprint
from . import routes 
report_bp = Blueprint('report', __name__, template_folder='templates')

