
from flask import Blueprint, render_template, redirect, url_for, flash, request
from models.database import db
from . import admin_bp
from app.user.user import User
from app.administration.admin import Admin
from .forms import EditMemberForm, AddMemberForm, WarnForm
from flask_login import current_user, login_required



@admin_bp.route('/admin', methods=['GET', 'POST'])
@login_required
def admin():
    if not current_user.is_authenticated:
        flash('You must be logged in.', 'danger')
        return redirect(url_for('user_bp.login'))

    if current_user.user_type != 'admin':
        flash('Access restricted to administrators.', 'danger')
        return redirect(url_for('user_bp.login'))

    # Route based on access level
    if current_user.access_level == 2:
        return redirect(url_for('admin_bp.manage_admin_user'))
    elif current_user.access_level == 3:
        return redirect(url_for('admin_bp.manage_admin_appoint'))
    elif current_user.access_level == 4:
        return redirect(url_for('admin_bp.manage_admin_super'))
    else:
        flash('Unknown admin access level.', 'danger')
        return redirect(url_for('user_bp.login'))

@admin_bp.route('/members', methods=['GET'])
def members():
    username = request.args.get('username', '').strip().lower()
    user_type = request.args.get('user_type', '').strip().lower()
    phone = request.args.get('phone', '').strip()

    all_members = Admin.get_all_members()
    

    # Apply filters
    filtered_members = []
    for m in all_members:
        if username and username not in m['user_name'].lower():
            continue
        if user_type and m['user_type'].lower() != user_type:
            continue
        if phone and phone not in m['phone_number']:
            continue
        filtered_members.append(m)

    return render_template('members.html', members=filtered_members)

@admin_bp.route('/admin_user', methods=['GET', 'POST'])
def manage_admin_user():
    add_member_form = AddMemberForm()
    edit_member_form = EditMemberForm()
    warn_form = WarnForm() 
    members = Admin.get_all_members()
    stats = {
        "total": len(members),
        "admins": sum(1 for m in members if m["user_type"] == "admin"),
        "clients": sum(1 for m in members if m["user_type"] == "client"),
        "professionals": sum(1 for m in members if m["user_type"] == "professional")
    }
    return render_template(
        'manage_admin_user.html',
        form=add_member_form,
        edit_form=edit_member_form,
        members=members, stats=stats, warn_form=warn_form
    )

@admin_bp.route('/admin_appoint', methods=['GET', 'POST'])
def manage_admin_appoint():

    return render_template('manage_admin_appoint.html')

@admin_bp.route('/admin_super', methods=['GET', 'POST'])
def manage_admin_super():
    add_member_form = AddMemberForm()
    edit_member_form = EditMemberForm()
    warn_form = WarnForm() 
    members = Admin.get_all_members()
    stats = {
        "total": len(members),
        "admins": sum(1 for m in members if m["user_type"] == "admin"),
        "clients": sum(1 for m in members if m["user_type"] == "client"),
        "professionals": sum(1 for m in members if m["user_type"] == "professional")
    }
    return render_template(
        'manage_admin_super.html',
        form=add_member_form,
        edit_form=edit_member_form,
        members=members, stats=stats, warn_form=warn_form
    )

@admin_bp.route('/add_member', methods=['GET', 'POST'])
def add_member():
    form = AddMemberForm()
    if form.validate_on_submit():
        username = form.username.data
        password = form.password.data
        email = form.email.data
        user_type = form.user_type.data
        phone = form.phone.data
        address = form.address.data
        age = form.age.data
        speciality = form.speciality.data
        access_level = form.access_level.data
        pay_rate = form.pay_rate.data

        success = Admin.create_member(
            user_name=username,
            password=password,
            email=email,
            user_type=user_type,
            phone_number=phone,
            address=address,
            age=age,
            speciality=speciality,
            access_level=access_level,
            pay_rate=pay_rate
        )
        
        if success:
            flash(f"Just added a new member {username}!", "success")
            return redirect(url_for('admin_bp.members'))
        else:
            flash("Error adding member", "error")
            return "Error adding member", 500
    else:
        flash("Some data needs to be validated!", "error")

    members = Admin.get_all_members()
    return render_template('members.html', members=members, form=form)


@admin_bp.route('/edit_member', methods=['GET', 'POST'])
def edit_member():
    member_user_name = request.form.get('member')
    if not member_user_name:
        flash('No member selected or invalid member username!', 'danger')
        return redirect(url_for('admin_bp.manage_admin_user'))

    user = User.get_by_username(member_user_name) 
    if not user:
        flash('Member not found!', 'danger')
        return redirect(url_for('admin_bp.manage_admin_user'))

    form = EditMemberForm()
    print("Form validation result:", form.validate_on_submit())
    print("Form validation errors:", form.errors)
    for field, errors in form.errors.items():
        print(f"Field '{field}' has errors: {errors}")

    if request.method == 'POST' and form.validate_on_submit():
        # Now update the user in the database
        success = Admin.update_member(
            username=form.username.data,
            email=form.email.data,
            user_type=form.user_type.data,
            phone_number=form.phone.data,
            address=form.address.data,
            age=form.age.data,
            speciality=form.speciality.data,
            access_level=form.access_level.data,
            pay_rate=form.pay_rate.data
        )

        if success:
            flash('Member updated successfully!', 'success')
            return redirect(url_for('admin_bp.manage_admin_user'))
        else:
            flash('Failed to update member.', 'danger')
            return redirect(url_for('admin_bp.manage_admin_user'))

    # Pre-fill form fields when displaying the form
    form.username.data = user.user_name
    form.email.data = user.email
    form.user_type.data = user.user_type
    form.phone.data = user.phone_number
    form.address.data = user.address
    form.age.data = user.age
    form.speciality.data = user.speciality
    form.access_level.data = user.access_level
    form.pay_rate.data = user.pay_rate

    return render_template('edit_member.html', form=form, member_user_name=member_user_name)


@admin_bp.route('/delete_member', methods=['POST'])
def delete_member():
    member_user_name = request.form.get('member')
    if not member_user_name:
        flash('No member selected or invalid member username!', 'danger')
        return redirect(url_for('admin_bp.manage_admin_user'))

    admin = Admin(member_user_name)
    if admin.delete_member(member_user_name):
        flash('Member deleted successfully!', 'success')
    else:
        flash('Failed to delete member.', 'danger')
    return redirect(url_for('admin_bp.manage_admin_user'))

@admin_bp.route('/add_appointment', methods=['GET', 'POST'])
def add_appointment():
    return redirect(url_for('appoint_bp.appoint_home'))

@admin_bp.route('/edit_appointment', methods=['GET', 'POST'])
def edit_appointment():
    return redirect(url_for('appoint_bp.appoint_home'))

@admin_bp.route('/delete_appointment', methods=['GET','POST'])
def delete_appointment():
    return redirect(url_for('appoint_bp.appoint_home'))

@admin_bp.route('/add_report', methods=['GET', 'POST'])
def add_report():
    if not current_user.is_authenticated:
        flash("You must be logged in to view this page.", "danger")
        return redirect(url_for('user_bp.login'))

    prof_id = current_user.id 
    return redirect(url_for('report_bp.view_reports', prof_id=prof_id))


@admin_bp.route('/edit_report/<int:report_id>', methods=['GET', 'POST'])
def edit_report(report_id):
    report = db.get_report_by_id(report_id)
    if not report:
        flash("Report not found.", "danger")
        return redirect(url_for('admin_bp.members'))

    appt = db.get_appointment_id(report.appointment_id)
    if not appt:
        flash("Appointment not found for this report.", "danger")
        return redirect(url_for('admin_bp.members'))

    return redirect(url_for('report_bp.modify_report', prof_id=appt['professional_id'], report_id=report_id))


@admin_bp.route('/delete_report/<int:report_id>', methods=['GET', 'POST'])
def delete_report(report_id):
    report = db.get_report_by_id(report_id)
    if not report:
        flash("Report not found.", "danger")
        return redirect(url_for('admin_bp.members'))

    appt = db.get_appointment_id(report.appointment_id)
    if not appt:
        flash("Appointment not found for this report.", "danger")
        return redirect(url_for('admin_bp.members'))

    return redirect(url_for('report_bp.delete_report', prof_id=appt['professional_id'], report_id=report_id))
@admin_bp.route('/warn_member', methods=['POST'])
@login_required
def warn_member():
    form = WarnForm()
    user_id = request.form.get('user_id')

    if form.validate_on_submit() and user_id:
        try:
            user_id = int(user_id)  # Cast to integer
            Admin.add_user_warning(user_id, form.warning_message.data, current_user.id)
            flash('Warning issued successfully.', 'success')
        except ValueError:
            flash('Invalid user ID.', 'danger')
    else:
        flash('Please select a member and enter a warning message.', 'danger')

    return redirect(url_for('admin_bp.admin'))

@admin_bp.route('/view_warnings/<int:user_id>', methods=['GET', 'POST'])
def view_warnings(user_id):
    warnings = Admin.get_user_warnings(user_id)
    print("Warnings passed to template:", warnings)
    return render_template('warnings.html', warnings=warnings)

@admin_bp.route('/block_member', methods=['GET', 'POST'])
def block_member():
    user_id = request.form.get('user_id')
    if user_id:
        with db.get_cursor() as cursor:
            cursor.execute("""
                UPDATE salon_user
                SET access_level = 0
                WHERE user_id = %s
            """, (user_id,))
            db.db_conn().commit()
        flash('Member blocked successfully.', 'success')
    else:
        flash('No member selected.', 'danger')

    return redirect(url_for('admin_bp.admin'))
