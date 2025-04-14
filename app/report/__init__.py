from flask import Blueprint
from app.report.forms import ReportForm 
report_bp = Blueprint('report', __name__, template_folder='templates')

