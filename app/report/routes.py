from flask import render_template, redirect, url_for, flash
from app.user.user import User, db
from flask_login import login_required, current_user
from app.report.report import Report
from . import report_bp
from .forms import AddReportForm, ModifyReportForm 

def prepare_report_page(prof_id):
    '''
    Fetches reports, professional name, user info, and writers dict for a given professional.
    Returns (reports, prof_name, user, writers)
    '''
    reports = db.get_prof_reports(prof_id)

    prof_obj = User.get_by_id(prof_id)
    prof_name = prof_obj.user_name if prof_obj else 'Unknown Professional'

    user = current_user if current_user.is_authenticated else None

    writers = {}
    for report in reports:
        writers[report.report_id] = User.get_by_id(report.writer_id)

    can_add = can_post_report(user, prof_id)

    return reports, prof_name, user, writers, can_add

def can_post_report(user, prof_id):
    """
    Returns True if:
      - user is a client AND has an appointment with prof_id
      - OR user is a professional AND is looking at their own page
    """
    if not user:
        return False
    
    if user.user_type in ['admin_appoint', 'admin_super']:
        return True

    if user.user_type == 'client':
        return db.has_appointment(user.id, prof_id)

    if user.user_type == 'professional':
        return user.id == prof_id

    return False

def can_edit_report(report, user):
    '''
    Returns True if:
      - user is a client AND is the writer of the report
      - OR user is a professional AND is looking at their own page
      - OR user is an admin
    '''
    if not report or not user.is_authenticated:
        return False

    if user.user_type in ['admin_appoint', 'admin_super']:
        return True

    return report.writer_id == user.id


@report_bp.route('/reports/<int:prof_id>', methods=['GET'])
def view_reports(prof_id):
    reports, prof_name, user, writers, can_add = prepare_report_page(prof_id)
    form = AddReportForm() if can_add else None

    return render_template(
        'reports.html',
        prof_name=prof_name,
        prof_id=prof_id,
        reports=reports,
        writers=writers,
        form=form,
        form_mode='add',
        can_add=can_add
    )

@report_bp.route('/reports/<int:prof_id>', methods=['POST'])
@login_required
def add_report(prof_id):
    '''
    Displays all reports for a given professional
    and allow to add new reports if client has/had a appointment
    with professional. finally, allow professional to add report too (reply).
    '''
    if not can_post_report(current_user, prof_id):
        flash('Not allowed to post here.', 'danger')
        return redirect(url_for('report_bp.view_reports', prof_id=prof_id))

    form = AddReportForm()
    if not form.validate_on_submit():
        flash('Please write something before submitting.', 'danger')
        return redirect(url_for('report_bp.view_reports', prof_id=prof_id))
    
    # decide which appointment to tie this to
    if current_user.user_type == 'client':
        appt_id = db.get_appointment_id(current_user.id, prof_id)
    else:  # professional replying on their own page OR ADMIN
        appt_id = db.get_latest_appointment_for_provider(prof_id)

    if not appt_id:
        flash('No appointment found to attach report to.', 'danger')
    else:
        db.add_report(appt_id, current_user.id, form.report_message.data)
        flash('Report submitted!', 'success')
    
    
    return redirect(url_for('report_bp.view_reports', prof_id=prof_id))

    
@report_bp.route('/reports/<int:prof_id>/modify/<int:report_id>', methods=['GET', 'POST'])
@login_required
def modify_report(prof_id, report_id):
    '''
    Displays all reports for a given professional and
    allow user to create a new report if they have/had appointment with professional
    '''
    reports, prof_name, user, writers, can_add = prepare_report_page(prof_id)

    # fetch the report user wants to modify
    report = db.get_report_by_id(report_id)

    if not can_edit_report(report, user):
        flash('Cannot modify this report.', 'danger')
        return redirect(url_for('report_bp.view_reports', prof_id=prof_id))
    
    form = ModifyReportForm()

    if form.validate_on_submit():
        db.update_report(report_id, form.report_message.data)
        flash('Report updated successfully.', 'success')
        return redirect(url_for('report_bp.view_reports', prof_id=prof_id))

    # fill message field with current message for report
    form.report_message.data = report.report_message

    return render_template(
      'reports.html',
      prof_name=prof_name,
      prof_id=prof_id,
      reports=reports,
      writers=writers,
      form=form,
      form_mode='modify',
      edit_report_id=report_id,
      can_add=can_add
    )

@report_bp.route('/reports/<int:prof_id>/delete/<int:report_id>', methods=['POST', 'GET'])
@login_required
def delete_report(prof_id, report_id):
    '''
    Allows a user to delete a report they wrote.
    '''
    report = db.get_report_by_id(report_id)
    if not can_edit_report(report, current_user):
        flash('Cannot delete this report.', 'danger')
    else:
        db.delete_report(report_id)
        flash('Report deleted successfully.', 'success')
    return redirect(url_for('report_bp.view_reports', prof_id=prof_id))


