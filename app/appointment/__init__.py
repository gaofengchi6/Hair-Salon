from flask import Blueprint
from app.appointment.forms import AppointForm 
appoint_bp = Blueprint('appoint', __name__, template_folder='templates')

