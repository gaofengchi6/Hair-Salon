from flask import render_template, redirect, url_for, flash, session
from app.user.user import User, db
from app.report.report import Report
from . import report_bp
from .forms import AddReportForm, ModifyReportForm 

def handle_add_report(user, prof_id, form):
    '''
    Handles the actual adding of a report based on user type.
    '''
    col_name = 'provider_id' if user.user_type == 'professional' else 'consumer_id'
    appointment = db.get_single_record('salon_appointment', col_name, user.id)

    if appointment:
        appointment_id = appointment[0]  # appointment_id
        provider_id = appointment[2]     # provider_id

        if provider_id == prof_id:
            db.add_report(appointment_id, user.id, form.report_message.data)
            return True

    return False

@report_bp.route('/reports/<int:prof_id>')
def add_report(prof_id):
    '''
    Displays all reports for a given professional
    and allow to add new reports if client has/had a appointment
    with professional. finally, allow professional to add report too (reply).
    '''
    #  fetch reports of professional
    reports = db.get_prof_reports(prof_id)

    # fetch prof's name
    prof_obj = User.get_by_id(prof_id)
    prof_name = prof_obj.user_name if prof_obj else 'not found (shouldnt happen!)'

    # check if logged in
    user_id = session.get('user_id')
    user = User.get_by_id(user_id) if user_id else None

    writers = {}
    for report in reports:
        writers[report.report_id] = User.get_by_id(report.writer_id)

    form = None # if the form is None, dont display it in the HTML reports page

    if user:
        form = AddReportForm()

        if form and form.validate_on_submit():
            success = handle_add_report(user, prof_id, form)
            if success:
                flash('report succesfully created', 'success')
            else:
                flash('No appointment found to create a report.', 'danger')
            return redirect(url_for('report_bp.add_report', prof_id=prof_id))

    return render_template('reports.html', reports = reports, prof_name = prof_name, 
                           form = form, prof_id = prof_id, user=user, writers=writers, form_mode='add')

    
@report_bp.route('/reports/<int:prof_id>/modify/<int:report_id>', methods=['GET', 'POST'])
def modify_report(prof_id, report_id):
    '''
    Displays all reports for a given professional and
    allow user to create a new report if they have/had appointment with professional
    '''
    reports = db.get_prof_reports(prof_id)
   
    # fetch prof's name
    prof_obj = User.get_by_id(prof_id)
    prof_name = prof_obj.user_name if prof_obj else 'not found (shouldnt happen!)'

    user_id = session.get('user_id')
    if not user_id:
        flash('Log in to modify report...', 'warning')
        return redirect(url_for('report_bp.add_report', prof_id=prof_id))

    user = User.get_by_id(user_id)
    writers = {}
    for report in reports:
        writers[report.report_id] = User.get_by_id(report.writer_id)

    # fetch the report user wants to modify
    report = db.get_report_by_id(report_id)

    # validate user owns the report
    if not report:
        flash('Cannot modify this report...', 'danger')
        return redirect(url_for('report_bp.add_report', prof_id=prof_id))
    
    if report.writer_id != user.id:
        flash('You cannot modify a report you did not write.', 'danger')
        return redirect(url_for('report_bp.view_reports', prof_id=prof_id))
    
    form = ModifyReportForm()

    if form.validate_on_submit():
        db.update_report(report_id, form.report_message.data)
        flash('Report updated successfully.', 'success')
        return redirect(url_for('report_bp.add_report', prof_id=prof_id))

    # fill message field with current message for report
    form.report_message.data = report.report_message

    return render_template('reports.html', reports = reports, prof_name = prof_name,
                        form = form, prof_id = prof_id, user=user, writers=writers, form_mode='modify')


