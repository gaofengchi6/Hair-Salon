from . import appoint_bp
from flask import render_template
from flask_login import login_required

@appoint_bp("/appoint")
@login_required
def appoint():
    #login required
    return render_template("appoint.html")

@appoint_bp("/show_appt_details/<int:appt_id>", methods=['POST', 'GET'])
@login_required
def show_appt_details(appt_id):
    # select from database where the appt id matches
    return render_template("appoint_details.html")

@appoint_bp("/")
@login_required
def delete_appt():
    ''

@appoint_bp("/<int:~appt_id>")
@login_required
def modify_appt(appt_id):
    # need to update the database too
    modify_appt = """
    <section id="modify_appt">
        <fieldset>
            <legend>MODIFY APPOINTMENT</legend>

        </fieldset>
    </section>"""