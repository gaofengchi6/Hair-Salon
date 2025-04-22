from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from models.database import db
from . import admin_bp
from .forms import EditMemberForm, AddMemberForm, AddAppointmentForm, EditAppointmentForm, AddReportForm, EditReportForm

#implement delete routes and edit member, warn member and block memeber first


@admin_bp.route('/add_member', methods=['GET', 'POST'])
@login_required
def add_member():
    form = AddMemberForm()
    if form.validate_on_submit():
        #not implemented yet
        flash('Member added successfully!', 'success')
        #return redirect(url_for('admin_bp.'))
    return render_template('admin.html', form=form)

@admin_bp.route('/edit_member/<int:member_id>', methods=['GET', 'POST'])
@login_required
def edit_member(member_id):
    form = EditMemberForm()
    if form.validate_on_submit():
        flash('Member updated successfully!', 'success')
        return redirect(url_for('admin_bp.members'))
    return render_template('admin.html', form=form)

@admin_bp.route('/delete_member/<int:member_id>', methods=['POST'])
@login_required
def delete_member(member_id):
    flash('Member deleted successfully!', 'success')
    return render_template('admin.html')

@admin_bp.route('/warn_member/<int:member_id>', methods=['POST'])
@login_required
def warn_member(member_id):
    flash('Member warned successfully!', 'warning')
    return render_template('admin.html')

@admin_bp.route('/add_appointment', methods=['GET', 'POST'])
@login_required
def add_appointment():
    form = AddAppointmentForm()
    if form.validate_on_submit():
        #not implemented yet
        flash('Appointment added successfully!', 'success')
        #return redirect(url_for('admin_bp.'))
    return render_template('admin.html', form=form)

@admin_bp.route('/edit_appointment/<int:appointment_id>', methods=['GET', 'POST'])
@login_required
def edit_appointment(appointment_id):
    form = EditAppointmentForm()
    if form.validate_on_submit():
        #not implemented yet
        flash('Appointment updated successfully!', 'success')
        #return redirect(url_for('admin_bp.'))
    return render_template('admin.html', form=form)

@admin_bp.route('/delete_appointment/<int:appointment_id>', methods=['POST'])
@login_required
def delete_appointment(appointment_id):
    #not implemented yet
    flash('Appointment deleted successfully!', 'success')
    return render_template('admin.html')

@admin_bp.route('/add_report', methods=['GET', 'POST'])
@login_required
def add_report():
    form = AddReportForm()
    if form.validate_on_submit():
        #not implemented yet
        flash('Report added successfully!', 'success')
        #return redirect(url_for('admin_bp.'))
    return render_template('admin.html', form=form)

@admin_bp.route('/edit_report/<int:report_id>', methods=['GET', 'POST'])
@login_required
def edit_report(report_id):
    form = EditReportForm()
    if form.validate_on_submit():
        #not implemented yet
        flash('Report updated successfully!', 'success')
        #return redirect(url_for('admin_bp.'))
    return render_template('admin.html', form=form)

@admin_bp.route('/delete_report/<int:report_id>', methods=['POST'])
@login_required
def delete_report(report_id):
    #not implemented yet
    flash('Report deleted successfully!', 'success')
    return render_template('admin.html')

