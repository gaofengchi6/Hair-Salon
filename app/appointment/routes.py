from . import appoint_bp
from flask import render_template

@appoint_bp("/appoint")
def appoint():
    #login required
    return render_template("appoint.html")

@appoint_bp("/show_appt_details/<appt_id>", methods=['POST', 'GET'])
def show_appt_details(appt_id):
    # select from database where the appt id matches
    return render_template("appoint_details.html")

@appoint_bp("/")
def delete_appt():
    ''

@appoint_bp("/")
def modify_appt():
    ''