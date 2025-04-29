from . import appoint_bp
from flask import render_template, flash, abort, redirect, url_for, request
from flask_login import login_required, current_user
from models.database import Database
from .forms import appt_forms, modify_appt
from .appoint import appoint_obj


def filter_appt(filter_wrd):
    db = Database()
    appt_lists = db.get_all_records("salon_appointment")
    if filter_wrd == "All":
        return appt_lists
    def filterby(x):
        print(f"x statusss : {x[1]}")
        return x[1] == filter_wrd
    filtered_list = filter(filterby, appt_lists)

    return filtered_list

def fetch_appointments(filterby, sortby):
    db = Database()
    appt_lists = filter_appt(filterby)
    appt_lists_sort = sort_appt(appt_lists, sortby)
    nber_appt = db.get_nber_of_records("salon_appointment")
    return appt_lists_sort, nber_appt

def process_appt_form(form):
    db = Database()
    res = db.get_single_value("salon_user", "user_name", form.attendee.data, "user_id")
    consumer_id = current_user.id
    details = {
        "status" : form.status.data,
        "venue" : form.venue.data,
        "date_appoint" : form.appt_date.data,
        "slot" : form.slots.data,
        "provider_name" : form.attendee.data,
        "service_name" : form.service_name.data,
        "service_duration" : int(form.duration.data),
        "price" : int(form.price.data),
        "consumer_id" : consumer_id,
        "provider_id" : res[0] if res else None,
        "consumer_name": current_user.user_name
    }
    return details

def appt_full_details_obj(appt_id):
    db = Database()
    details_section = db.get_single_record("salon_appointment", "appointment_id", appt_id)
        #updated dict
    fulldetails = {
        "appointment_id" : int(appt_id),
        "status" : details_section[1],
        "venue" : details_section[5],
        "appt_date" : details_section[3],
        "slots" : details_section[4],
        "provider_name" : details_section[9],
        "service_name" : details_section[12],
        "duration" : int(details_section[10]),
        "price" : int(details_section[11]),
        "consumer_id": int(details_section[6]),
        "consumer_name": str(details_section[8]),
        "provider_id": int(details_section[7]),
        "provider_name": str(details_section[9])
        }
    appt_obj = appoint_obj(**fulldetails).__fulldetails__()
    return appt_obj

def get_old_appt_details(appt_id):
    db = Database()
    old_appt = db.get_single_record("salon_appointment", "appointment_id", appt_id)

    details = {
        "status" : old_appt[1],
        "venue" : old_appt[5],
        "date_appoint" : old_appt[3],
        "slot" : old_appt[4],
        "provider_name" : old_appt[9],
        "consumer_name" : old_appt[8],
        "service_name" : old_appt[12],
        "service_duration" : int(old_appt[10]),
        "price" : old_appt[11]
        # consumer id is missing 
    }
    return details

def sort_appt(appts, sortby):
    if sortby == "Date":
        index = 3
    elif sortby == "slot":
        index = 4
    elif sortby == "professional":
        index = 9
    elif sortby == "Customer":
        index = 8
    sorted_list = sorted(appts, key=lambda x: x[index])

    return sorted_list

@appoint_bp.route("/appoint", methods=["POST", "GET"])
@login_required
def appoint_home():
    db = Database()
    # should the status of a create appt really be like that?
    form = appt_forms()
    user_action = "Create Appointment"
    if request.method == "POST" and not form.submit.data:
        appt_fetch = fetch_appointments(form.filter.data, form.sort.data)
        flash("filter applied!!!", "success")
        return render_template("appoint.html", 
                         appt_form=form, 
                         user_action=user_action, 
                         nber_appt=appt_fetch[1], 
                         appointments=appt_fetch[0])
    
    appt_fetch = fetch_appointments(form.filter.data, form.sort.data)

    if request.method == "POST":
        if form.validate_on_submit():
            # Check if this is a filter/sort change or appointment creation
            if form.submit.data:  # This is an appointment creation
                details = process_appt_form(form)
                if details:
                    try:
                        db.insert_into_table("salon_appointment", **details)
                        flash("successfully created your appointment", "success")
                        return redirect(url_for("appoint_bp.appoint_home"))
                    except Exception as e:
                        abort(404, e)
                else:
                    flash("could not create appointment", "danger")
            else:
                appt_fetch = fetch_appointments(form.filter.data, form.sort.data)
                flash("Filter/Sort updated", "success")
        else:
            flash("invalid form data. Please correct and try again", "danger")
    
    return render_template("appoint.html", 
                         appt_form=form, 
                         user_action=user_action, 
                         nber_appt=appt_fetch[1], 
                         appointments=appt_fetch[0])


@appoint_bp.route("/appoint_details/<int:appt_id>", methods=['POST', 'GET'])
@login_required
def show_appt_details(appt_id):
    # set the display of the appointment to be display="block"
    db = Database()
    # appt_fetch = fetch_appointments()
    user_action = "Create Appointment"

    form = appt_forms()
    appt_fetch = fetch_appointments(form.filter.data, form.sort.data)
    if request.method == "POST":
        if form.validate_on_submit():
            # res = db.get_single_value("salon_user", "user_name", form.attendee.data, "user_id")   
            details = process_appt_form(form)
            if details:
                # new_appt = appoint_obj(**details)
                try:
                    db.insert_into_table("salon_appointment", **details)
                    appt_fetch = fetch_appointments(form.filter.data, form.sort.data)
                except Exception as e:
                    abort(404, e)
                flash("successfully created your appointment", "success")
                return [
                    appt_fetch[0],
                    appt_fetch[1],
                    user_action,
                    form
                ]
            else:
                flash("could not create appoinment", "danger")
    try:
        appt_obj = appt_full_details_obj(appt_id)
        return render_template("appoint.html", appt_form=form, user_action=user_action, nber_appt=appt_fetch[1], appointments=appt_fetch[0], appt_obj=appt_obj)
    except Exception as e:
        abort(404, e)


@appoint_bp.route("/delete/<int:appt_id>", methods=['POST', 'GET'])
@login_required
def delete_appt(appt_id):
    db = Database()
    try:
        # if db.get_single_record("salon_report", "appointment_id", appt_id):
        db.delete_from_table("salon_report", "appointment_id", appt_id)
        flash("delete appt from reports table")
        db.delete_from_table("salon_appointment", "appointment_id", appt_id)
        flash("sucessfully deleted the appointment", "success")

        return redirect(url_for("appoint_bp.appoint_home"))
    except Exception as e:
        abort(404, e)

@appoint_bp.route("/modify/<int:appt_id>")
@login_required
def modify_appoint(appt_id):
    # need to update the database too
    db = Database()
    # NEED TO CREATE A CUSTOMER ID AND PROVIDER ID TO HAVE DATA TO INSERT INTO THE APPT TABLE
    # appt_fetch = fetch_appointments()
    # nber_appt = db.get_nber_of_records("salon_appointment")
    user_action = "Modify Appointment"
    details = get_old_appt_details(appt_id)
    form = modify_appt(**details)
    appt_fetch = fetch_appointments(form.filter.data, form.sort.data)

    # add if request is post condition
    if form.validate_on_submit():
        details = process_appt_form(form)

        if details:
            [db.update_table("salon_appointment", k, v, "appointment_id", appt_id) for k, v in details.items()]
            flash("appointment updated successfully", "success")
            return redirect(url_for("appoint_bp.appoint_home"))
        else:
            flash("could not update appointment", "danger")
        return render_template("appoint.html", appt_form=form, user_action=user_action, nber_appt=appt_fetch[1], appointments=appt_fetch[0])
    return render_template("appoint.html", appt_form=form, user_action=user_action, nber_appt=appt_fetch[1], appointments=appt_fetch[0])
    
