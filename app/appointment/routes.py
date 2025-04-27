from . import appoint_bp
from flask import render_template, flash, abort, redirect, url_for
from flask_login import login_required
from models.database import Database
from .forms import appt_forms, modify_appt
from .appoint import appoint_obj

@appoint_bp.route("/appoint")
@login_required
def appoint_home():
    db = Database()
    appt_lists = db.get_all_records("salon_appointment")
    # print(f"appt_lists {appt_lists}")
    nber_appt = db.get_nber_of_records("salon_appointment")
    user_action = "Create Appointment"
    form = appt_forms()
    if form.validate_on_submit():
        details = {
            "status" : form.status.data,
            "venue" : form.venue.data,
            "appt_date" : form.appt_date.data,
            "slots" : form.slots.data,
            "attendee" : form.attendee.data,
            "service_name" : form.service_name.data,
            "duration" : int(form.duration.data),
            "price" : int(form.price.data)
        }
        # print(f"in get obj: {details}")
        # return details
        print(f"did getobj return anything? {details}")
        if details:
            new_appt = appoint_obj(**details)
            try:
                db.insert_into_table("salon_appointment", **new_appt)
            except Exception as e:
                abort(404, e)
            flash("successfully created your appointment", "success")
            return render_template("appoint.html", appt_form=form, user_action=user_action, nber_appt=nber_appt, appointments=appt_lists)
        else:
            flash("could not create appoinment", "failure")
    # flash("invalid form data. Please correct and try again", "failure")
    return render_template("appoint.html", appt_form=form, user_action=user_action, nber_appt=nber_appt, appointments=appt_lists)
    

@appoint_bp.route("/<int:appt_id>", methods=['POST', 'GET'])
@login_required
def show_appt_details(appt_id):
    # set the display of the appointment to be display="block"
    db = Database()
    # select from database where the appt id matches
    try:
        details_section = db.get_single_record("salon_appointment", "appointment_id", appt_id)
        details = {
            "status" : details_section[1],
            "venue" : details_section[5],
            "appt_date" : details_section[3],
            "slots" : details_section[4],
            "attendee" : details_section[9],
            "service_name" : details_section[12],
            "duration" : int(details_section[10]),
            "price" : int(details_section[11])
        }
        appt_obj = appoint_obj(**details)
        return redirect("appoint_home", appt_obj=appt_obj.__fulldetails__())
    except Exception as e:
        abort(404, e)


@appoint_bp.route("/<int:appt_id>")
@login_required
def delete_appt(appt_id):
    db = Database()
    try:
        db.delete_from_table("salon_appointment", f"appointment_id={appt_id}")
        return redirect(url_for("appoint_home"))
    except Exception as e:
        abort(404, e)

@appoint_bp.route("/modify/<int:appt_id>")
@login_required
def modify_appoint(appt_id):
    # need to update the database too
    db = Database()
    # dont re
    old_appt = db.get_single_record("salon_appointment", "appointment_id", appt_id)
    appt_lists = db.get_all_records("salon_appointment")
    # print(f"appt_lists {appt_lists}")
    nber_appt = db.get_nber_of_records("salon_appointment")
    user_action = "Create Appointment"
    # #setting the defaul values of modify to be the values of old_appt
    print(f"this is the old appt: {old_appt}")
    details = {
        "status" : old_appt[1],
        "venue" : old_appt[5],
        "appt_date" : old_appt[3],
        "slots" : old_appt[4],
        "attendee" : old_appt[9],
        "service_name" : old_appt[12],
        "duration" : int(old_appt[10]),
        "price" : old_appt[11]
    }
    form = modify_appt(**details)
    # form.__init__()
    if form.validate_on_submit():
        details = {
            "status" : form.status.data,
            "venue" : form.venue.data,
            "appt_date" : form.appt_date.data,
            "slots" : form.slots.data,
            "attendee" : form.attendee.data,
            "service_name" : form.service_name.data,
            "duration" : int(form.duration.data),
            "price" : int(form.price.data)
        }

        if details:
            [db.update_table("salon_appointment", k, v, "appointment_id", appt_id) for k, v in details.items()]
            flash("appointment updated successfully", "success")
            return redirect(url_for("appoint_home"))
        else:
            flash("could not update appointment", "failure")
        return render_template("appoint.html", appt_form=form, user_action=user_action, nber_appt=nber_appt, appointments=appt_lists)
        # print(f"in get obj: {details}")
        # return details
    # flash("invalid form data. Please correct and try again", "failure")
    # if new_appt_form.validate_on_submit():
    # details = get_appt_obj("modify", id=appt_id)
    return render_template("appoint.html", appt_form=form, user_action=user_action, nber_appt=nber_appt, appointments=appt_lists)
    