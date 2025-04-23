from flask import Blueprint, render_template, redirect, url_for, flash
from models.database import db
from . import admin_bp
from app.user.user import User
from app.appointment.appointment import Appointment
from app.report.report import Report
from app.administration.admin import Admin
from .forms import EditMemberForm, AddMemberForm
from app.appointment.forms import appt_forms, modify_appt
from app.report.forms import AddReportForm, ModifyReportForm
#1)need a warm member function to implement. 2) html

@admin_bp.route('/admin', methods=['GET', 'POST'])
def admin():
    return render_template('admin.html')

@admin_bp.route('/add_member', methods=['GET', 'POST'])
def add_member():
    form = AddMemberForm()
    if form.validate_on_submit():
        user = User.create_user(
            user_name=form.username.data,
            password=form.password.data,
            email=form.email.data,
            user_type=form.user_type.data,
            phone_number=form.phone.data,
            address=form.address.data,
            age=form.age.data
        )
        if user:
            flash('Member added successfully!', 'success')
        else:
            flash('Failed to add member.', 'danger')
        return redirect(url_for('admin_bp.members'))
    return render_template('admin.html', form=form)

@admin_bp.route('/edit_member/<int:member_id>', methods=['GET', 'POST'])
def edit_member(member_id):
    form = EditMemberForm()
    user = User.get_by_id(member_id)
    if not user:
        flash('Member not found!', 'danger')
        return redirect(url_for('admin_bp.members'))
    if form.validate_on_submit():
        success = User.update_user(
            user_id=member_id,
            user_name=form.username.data,
            password=user.password_hash, 
            email=form.email.data,
            user_type=form.user_type.data,
            phone_number=form.phone.data,
            address=form.address.data,
            age=form.age.data,
            speciality=user.speciality,
            access_level=user.access_level,
            user_image=user.user_image,
            pay_rate=user.pay_rate,
            active=user.active
        )
        if success:
            flash('Member updated successfully!', 'success')
        else:
            flash('Failed to update member.', 'danger')
        return redirect(url_for('admin_bp.members'))
    return render_template('admin.html', form=form)

@admin_bp.route('/delete_member/<int:member_id>', methods=['POST'])
def delete_member(member_id):
    admin = Admin(member_id)
    if admin.delete_member(member_id):
        flash('Member deleted successfully!', 'success')
    else:
        flash('Failed to delete member.', 'danger')
        return redirect(url_for('admin_bp.members'))
    return render_template('admin.html')

@admin_bp.route('/members', methods=['GET'])
def members():
    members = Admin.get_all_members()
    return render_template('members.html', members=members)

@admin_bp.route('/add_appointment', methods=['GET', 'POST'])
def add_appointment():
    return redirect(url_for('appoint_bp.appoint'))

@admin_bp.route('/edit_appointment/<int:appointment_id>', methods=['GET', 'POST'])
def edit_appointment(appointment_id):
    return redirect(url_for('appoint_bp.appoint'))

@admin_bp.route('/delete_appointment/<int:appointment_id>', methods=['POST'])
def delete_appointment(appointment_id):
    admin = Admin(appointment_id)
    if admin.delete_appointment(appointment_id):
        flash('Appointment deleted successfully!', 'success')
    else:
        flash('Failed to delete appointment.', 'danger')
    return redirect(url_for('appoint_bp.appoint'))

@admin_bp.route('/add_report', methods=['GET', 'POST'])
def add_report():
    return redirect(url_for('report_bp.reports'))

@admin_bp.route('/edit_report/<int:report_id>', methods=['GET', 'POST'])
def edit_report(report_id):
    return redirect(url_for('report_bp.reports'))

@admin_bp.route('/delete_report/<int:report_id>', methods=['POST'])
def delete_report(report_id):
    admin = Admin(report_id)
    if admin.delete_report(report_id):
        flash('Report deleted successfully!', 'success')
    else:
        flash('Failed to delete report.', 'danger')
    return redirect(url_for('report_bp.reports'))
