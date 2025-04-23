from . import appoint_bp
from flask import render_template, flash, abort, redirect, url_for
from flask_login import login_required
from models.database import Database
from forms import appt_forms
from appoint import appoint_obj

def get_appt_obj(self):
    appt_form = appt_forms()
    if appt_form.validate_on_submit():
        details = {
            "status" : appt_form.status.data,
            "venue" : appt_form.venue.data,
            "appt_date" : appt_form.appt_date.data,
            "slots" : appt_form.slots.data,
            "attendee" : appt_form.attendee.data,
            "service_name" : appt_form.service_name.data,
            "duration" : int(appt_form.duration.data),
            "price" : int(appt_form.price.data)
        }
        return details
    flash("invalid form data. Please correct and try again", "failure")

@appoint_bp("/appoint")
@login_required
def appoint_home():
    db = Database()
    appt_lists = db.get_all_records("salon_appointment")
    nber_appt = db.get_nber_of_records("salon_appointment")
    user_action = "Create Appointment"
    details = get_appt_obj()
    appt_form = appt_forms()
    if details:
        new_appt = appoint_obj(**details)
        try:
            db.insert_into_table("salon_appointment", **new_appt)
        except Exception as e:
            abort(404, e)
        flash("successfully created your appointment", "success")
        return render_template("appoint.html", appt_form=appt_form, user_action=user_action, nber_appt=nber_appt, appointments=appt_lists)
    else:
        flash("could not create appoinment", "failure")


@appoint_bp("/<int:appt_id>", methods=['POST', 'GET'])
@login_required
def show_appt_details(appt_id):
    db = Database()
    # select from database where the appt id matches
    try:
        details_section = db.get_single_record("salon_appointment", "appointment_id", int(appt_id))
        appt_obj = appoint_obj(**details_section)
        return redirect("appoint_home", appt_obj=appt_obj.__fulldetails__())
    except Exception as e:
        abort(404, e)


@appoint_bp("/<int:appt_id>")
@login_required
def delete_appt(appt_id):
    db = Database()
    try:
        db.delete_from_table("salon_appointment", f"appointment_id=={int(appt_id)}")
        return redirect(url_for("appoint_home"))
    except Exception as e:
        abort(404, e)

@appoint_bp("/<int:appt_id>")
@login_required
def modify_appt(appt_id):
    # need to update the database too
    modify_appt = """
    <section id="modify_appt">
        <fieldset>
            <legend>MODIFY APPOINTMENT</legend>

        </fieldset>
    </section>"""