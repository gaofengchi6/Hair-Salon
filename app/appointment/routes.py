from . import appoint_bp
from flask import render_template, flash, abort, redirect, url_for, request
from flask_login import login_required, current_user
from models.database import Database
from .forms import appt_forms, modify_appt
from .appoint import appoint_obj


def filter_appt(db, filter_wrd):
    """Filter appointments based on the provided filter criteria."""
    # db = Database()
    appt_lists = db.get_all_records("salon_appointment")
    if filter_wrd == "All":
        return appt_lists
    def filterby(x):
        print(f"x statusss : {x[1]}")
        return x[1] == filter_wrd
    filtered_list = filter(filterby, appt_lists)

    return filtered_list

def fetch_appointments(db, filterby, sortby):
    """Fetch and process appointments based on filter and sort criteria."""
    # db = Database()
    appt_lists = filter_appt(db, filterby)
    appt_lists_sort = sort_appt(appt_lists, sortby)
    nber_appt = db.get_nber_of_records("salon_appointment")
    return appt_lists_sort, nber_appt

def process_appt_form(db, form):
    """Process appointment form data and prepare it for database insertion."""
    # db = Database()
    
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
        # "price" : int(form.price.data),
        "price" : get_price(form.service_name.data),
        "consumer_id" : consumer_id,
        "provider_id" : res[0] if res else None,
        "consumer_name": current_user.user_name
    }
    return details

def appt_full_details_obj(db, appt_id):
    """Get full details of a specific appointment."""
    # db = Database()
    print(f"appt_id: {appt_id}")
    details_section = db.get_single_record("salon_appointment", "appointment_id", appt_id)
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

def get_old_appt_details(db, appt_id):
    """Retrieves the details of an existing appointment for us to modify it."""
    # db = Database()
    old_appt = db.get_single_record("salon_appointment", "appointment_id", appt_id)
    print(f"old_appt: {old_appt}")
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
    }
    return details

def sort_appt(appts, sortby):
    """Sorts appointments based on the specific type."""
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

def is_valid_slotProvider(db, form):
    """Check if the slot for a specific provider is already taken in the database using provider name."""
    # db = Database()
    data = {
        "provider_name": form.attendee.data, 
        "slot": form.slots.data,
        "date_appoint": form.appt_date.data
    }

    existing_appointments = db.get_records_with_condition(
        "salon_appointment", **data
    )
    print(f"existing appointments: {existing_appointments}")
    if existing_appointments:
        return False
    return True

def slot_check(form):
    """Check if the selected slot is valid based on the day of the week."""

    if form.is_weekday() == "Wednesday" or form.is_weekday() == "Sunday":
        # flash("The salon is closed on Wednesdays and Sundays. Do pick another date", "danger") if form.submit.data else None
        return False
    if form.is_weekday() == "Monday" or form.is_weekday() == "Tuesday":
        slot_list = ["12-1", "1-2", "2-3", "3-4", "4-5", "5-6"]
        if form.slots.data not in slot_list:
            # flash("The salon is open from 12pm to 6pm on Mondays and Tuesdays. Do pick another time", "danger")
            return False
        else:
            return True
    if form.is_weekday() == "Thursday" or form.is_weekday() == "Friday":
        slot_list = ["12-1", "1-2", "2-3", "3-4", "4-5", "5-6", "7-8", "8-9"]
        if form.slots.data not in slot_list:
            # flash("The salon is open from 12pm to 9pm on Thursdays and Fridays. Do pick another time", "danger")
            return False
        else:
            return True
    if form.is_weekday() == "Saturday":
        slot_list = ["9-10", "10-11", "11-12", "12-1", "1-2", "2-3"]
        if form.slots.data not in slot_list:
            # flash("The salon is open from 9am to 3pm on Saturdays. Do pick another time", "danger") 
            return False
        else:
            return True 

def get_price(service_name):
    if service_name == "dreads retwist":
        return 100
    elif service_name == "buzzcut":
        return 50
    elif service_name == "braids":
        return 125
    elif service_name == "twisting":
        return 120
    elif service_name == "blowdry":
        return 70
    elif service_name == "bald core":
        return 45
    elif service_name == "dyeing":
        return 200
    return 0

@appoint_bp.route("/appoint", methods=["POST", "GET"])
def appoint_home():
    """Main appointment management route for displaying, filtering, and creating appointments."""
    
    db = Database()
    form = appt_forms()
    form.update_slot_list()  # Ensure slot list is updated before rendering the form

    user_action = "Create Appointment"
    if request.method == "POST" and not form.submit.data:
        appt_fetch = fetch_appointments(db, form.filter.data, form.sort.data)
        flash("filter applied!!!", "success")
        return render_template("appoint.html", 
                        appt_form=form, 
                        user_action=user_action, 
                        nber_appt=appt_fetch[1], 
                        appointments=appt_fetch[0])
    
    appt_fetch = fetch_appointments(db, form.filter.data, form.sort.data)

    if request.method == "POST":
        if current_user.is_authenticated:
            if current_user.access_level == 1 or current_user.access_level == 2:
                if form.validate_on_submit():
                    if form.submit.data:
                        details = process_appt_form(db, form)
                        good_slot_check = slot_check(form)
                        if not good_slot_check:
                            flash("The selected slot is not available. Please choose another slot.", "danger")
                            return redirect(url_for("appoint_bp.appoint_home"))
                        if details and good_slot_check:
                            if not is_valid_slotProvider(db, form):
                                flash("The selected slot for this provider is already taken. Please choose another slot.", "danger")
                                return redirect(url_for("appoint_bp.appoint_home"))
                            try:
                                db.insert_into_table("salon_appointment", **details)
                                flash("successfully created your appointment", "success")
                                return redirect(url_for("appoint_bp.appoint_home"))
                            except Exception as e:
                                abort(404, e)
                        else:
                            flash("could not create appointment", "danger")
                            return redirect(url_for("appoint_bp.appoint_home"))
                    else:
                        appt_fetch = fetch_appointments(db, form.filter.data, form.sort.data)
                        flash("Filter/Sort updated", "success")
                else:
                    flash("invalid form data. Please correct and try again", "danger")
            else:
                flash("Insufficient authority!! Please create an account")
                return redirect(url_for("user_bp.home"))
        else:
            flash("Not logged in!! Cannot create appointment")
            return redirect(url_for("user_bp.register"))
        
    return render_template("appoint.html", 
                        appt_form=form, 
                        user_action=user_action, 
                        nber_appt=appt_fetch[1], 
                        appointments=appt_fetch[0])

@appoint_bp.route("/appoint_details/<int:appt_id>", methods=['POST', 'GET'])
@login_required
def show_appt_details(appt_id):
    """Display detailed information about a specific appointment."""
    db = Database()
    user_action = "Create Appointment"
    form = appt_forms()
    appt_fetch = fetch_appointments(db, form.filter.data, form.sort.data)
    if request.method == "POST":
        if form.validate_on_submit():
            details = process_appt_form(db, form)
            good_slot_check = slot_check(form)
            if not good_slot_check:
                flash("The selected slot is not available. Please choose another slot.", "danger")
                return redirect(url_for("appoint_bp.appoint_home"))
            if details and good_slot_check:
                if not is_valid_slotProvider(db, form):
                    flash("The selected slot for this provider is already taken. Please choose another slot.", "danger")
                    return redirect(url_for("appoint_bp.appoint_home"))
            
                try:
                    db.insert_into_table("salon_appointment", **details)
                    appt_fetch = fetch_appointments(db, form.filter.data, form.sort.data)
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
                return redirect(url_for("appoint_bp.appoint_home"))
    try:
        appt_obj = appt_full_details_obj(db, appt_id)
        return render_template("appoint.html", appt_form=form, user_action=user_action, nber_appt=appt_fetch[1], appointments=appt_fetch[0], appt_obj=appt_obj)
    except Exception as e:
        abort(404, e)


@appoint_bp.route("/delete/<int:appt_id>", methods=['POST', 'GET'])
@login_required
def delete_appt(appt_id):
    """Delete a specific appointment and its the row on the records table that is linked with it"""
    if current_user.is_authenticated:
        if current_user.user_type == "admin":
            db = Database()
            try:
                db.delete_from_table("salon_report", "appointment_id", appt_id)
                flash("delete appt from reports table")
                db.delete_from_table("salon_appointment", "appointment_id", appt_id)
                flash("sucessfully deleted the appointment", "success")

                return redirect(url_for("appoint_bp.appoint_home"))
            except Exception as e:
                abort(404, e)
        else:
            flash("Cannot perform action. Need higher privileges", "danger")
            return redirect(url_for("appoint_bp.appoint_home"))
    else:
        flash("Not logged in!! Cannot delete appointment")
        return redirect(url_for("user_bp.register"))

@appoint_bp.route("/modify/<int:appt_id>", methods=['POST', 'GET'])
@login_required
def modify_appoint(appt_id):
    """Modify an existing appointment."""
    db = Database()
    appt_owner1 = db.get_single_value("salon_appointment", "appointment_id", appt_id, "consumer_name")[0]
    appt_owner2  = db.get_single_value("salon_appointment", "appointment_id", appt_id, "provider_name")[0]
    
    if current_user.is_authenticated:
        if current_user.user_type == "admin" or current_user.user_name == appt_owner1 or current_user.user_name == appt_owner2:
            
            user_action = "Modify Appointment"
            details = get_old_appt_details(db, appt_id)
            form = modify_appt()
            form.set_old_fields(**details)
            # form.update_slot_list()
            appt_fetch = fetch_appointments(db, "All", "Date")


            if request.method == "POST" :
                
                form.update_slot_list()
                if form.validate_on_submit():
                    appt_fetch = fetch_appointments(db, form.filter.data, form.sort.data)

                    # print(f"we in validate_on_submit")
                    details = process_appt_form(db, form)
                    good_slot_check = slot_check(form)
                    if not good_slot_check:
                        flash("The selected slot is not available. Please choose another slot.", "danger")
                        return redirect(url_for("appoint_bp.modify_appoint", appt_id=appt_id))
                    if details and good_slot_check:
                        if not is_valid_slotProvider(db, form):
                            flash("The selected slot for this provider is already taken. Please choose another slot.", "danger")
                            return redirect(url_for("appoint_bp.modify_appoint", appt_id=appt_id))
            
                        [db.update_table("salon_appointment", k, v, "appointment_id", appt_id) for k, v in details.items()]
                        flash("appointment updated successfully", "success")
                        return redirect(url_for("appoint_bp.appoint_home"))
                    else:
                        flash("could not update appointment", "danger")
                        # return redirect(url_for("appoint_bp.modify_appoint", appt_id=appt_id))
                        return render_template("appoint.html", appt_form=form, user_action=user_action, nber_appt=appt_fetch[1], appointments=appt_fetch[0])
                else:
                    # return redirect(url_for("appoint_bp.modify_appoint", appt_id=appt_id))
                    render_template("appoint.html", appt_form=form, user_action=user_action, nber_appt=appt_fetch[1], appointments=appt_fetch[0])

            return render_template("appoint.html", appt_form=form, user_action=user_action, nber_appt=appt_fetch[1], appointments=appt_fetch[0])
            
        else:
            flash("Not your appointment?!?! Need elevated privileges", "danger")
            return redirect(url_for("appoint_bp.appoint_home"))
    else:
        flash("Not logged in!! Cannot modify appointment")
        return redirect(url_for("user_bp.register"))

@appoint_bp.route("/update_slots", methods=["POST", "GET"])
def update_slots():
    """API endpoint to update slots based on the selected date."""
    
    data = request.get_json() 
    print(data) # Parse JSON data from the request
    selected_date = data.get("appt_date")  # Extract the date
    print(f"selected date: {selected_date}")
    if selected_date:
        form = appt_forms()

        form.appt_date.data = selected_date
        form.update_slot_list()
        return {"slots": form.slot_list}, 200
    return {"error": "Invalid date selected."}, 400

