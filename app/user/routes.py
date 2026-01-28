from flask import render_template, redirect, url_for, flash, request, current_app
from flask_login import login_user, logout_user, login_required, current_user

from app.administration.admin import Admin
from . import user_bp
from .forms import RegistrationForm, LoginForm, ProfileUpdateForm, CreateInviteForm, ChangePasswordForm, ActivationForm
from .user import User  
from .invite import InviteCode
from models.database import db
import secrets
import os
from werkzeug.utils import secure_filename
import bcrypt



def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']          
def log_user_action(user_id, action):
    try:
        with db.get_cursor() as cursor:
            cursor.execute("""
                INSERT INTO user_log (user_id, action)
                VALUES (%s, %s)
            """, (user_id, action))
            db.db_conn().commit()
    except Exception as e:
        print("Log error:", e)

# Registration

@user_bp.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User.create_user(
            user_name=form.user_name.data,
            password=form.password.data,
            email=form.email.data,
            user_type=form.user_type.data,
            invite_code=form.invite_code.data.strip(),
            address=form.address.data,
            phone_number=form.phone_number.data,
            age=form.age.data
        )

        if user:
            flash("Registration successful! Please log in.", "success")
            return redirect(url_for('user_bp.login'))
        else:
            flash("Registration failed. Username or email might already exist.", "danger")

    return render_template('register.html', form=form)
def is_user_blocked(user):
    return getattr(user, 'access_level', 1) == 0
# Login
@user_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.get_by_username(form.user_name.data)
        
        if user and user.check_password(form.password.data):
            if is_user_blocked(user):
                flash("Your account has been blocked. Contact an administrator.", "danger")
                return redirect(url_for('user_bp.login'))
            login_user(user)
            flash("Logged in successfully!", "success")
            log_user_action(user.id, "Logged in")
            return redirect(url_for('main_bp.home'))
        else:
            flash("Invalid credentials", "danger")
    return render_template('login.html', form=form)

# Logout
@user_bp.route('/logout')
@login_required
def logout():
    log_user_action(current_user.id, "Logged out")
    logout_user()
    flash("You have been logged out.", "info")

    return redirect(url_for('main_bp.home'))



# Profile
@user_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    warnings = Admin.get_user_warnings(current_user.id)
    form = ProfileUpdateForm()
    if form.validate_on_submit():
        try:
            if form.user_image.data:
                file = form.user_image.data
                if allowed_file(file.filename):
                    user_image_filename = secure_filename(file.filename)

                    upload_folder = os.path.join(current_app.root_path, 'static', 'profile_images')
                    if not os.path.exists(upload_folder):
                        os.makedirs(upload_folder)

                    image_path = os.path.join(upload_folder, user_image_filename)
                    file.save(image_path)

                    current_user.user_image = user_image_filename
                else:
                    flash("Invalid file type. Please upload an image.", "danger")
                    return redirect(url_for('user_bp.profile'))  

            with db.get_cursor() as cursor:
                cursor.execute("""
                    UPDATE salon_user
                    SET email = %s, phone_number = %s, address = %s, user_image = %s, age = %s
                    WHERE user_id = %s
                """, (form.email.data, form.phone_number.data, form.address.data,
                    current_user.user_image, form.age.data, current_user.id))

                db.db_conn().commit()

            flash("Profile updated successfully", "success")
            log_user_action(current_user.id, "Updated profile")
            return redirect(url_for('user_bp.profile'))
        except Exception as e:
            print("Profile update error:", e)
            flash("An error occurred updating your profile.", "danger")
    return render_template('profile.html', form=form, warnings=warnings)

#invite creating
@user_bp.route('/create_invite', methods=['GET', 'POST'])
@login_required
def create_invite():
    if current_user.user_type != 'admin':
        flash("Access denied.", "danger")
        return redirect(url_for('main_bp.home'))
    
    form = CreateInviteForm()
    if form.validate_on_submit():
        code = secrets.token_hex(4).upper()
        try:
            with db.get_cursor() as cursor:
                cursor.execute("""
                    INSERT INTO invite_code (code, speciality, max_uses, active)
                    VALUES (%s, %s, %s, TRUE)
                """, (code, form.speciality.data, form.max_uses.data))
                db.db_conn().commit()
            flash(f"Invite code {code} created for {form.speciality.data}!", "success")
        except Exception as e:
            print("Invite creation error:", e)
            flash("Failed to create invite code.", "danger")
        return redirect(url_for('user_bp.create_invite'))

    return render_template('create_invite.html', form=form)

#password change
@user_bp.route('/change_password', methods=['GET', 'POST'])
@login_required
def change_password():
    form = ChangePasswordForm()
    if form.validate_on_submit():
        try:
            current_hashed = current_user.password_hash.encode('utf-8') if isinstance(current_user.password_hash, str) else current_user.password_hash
            current_input = form.current_password.data.encode('utf-8')

            if not bcrypt.checkpw(current_input, current_hashed):
                flash("Current password is incorrect.", "danger")
                return redirect(url_for('user_bp.change_password'))

            new_password_bytes = form.new_password.data.encode('utf-8')
            new_hashed = bcrypt.hashpw(new_password_bytes, bcrypt.gensalt())

            new_hashed_str = new_hashed.decode('utf-8')

            with db.get_cursor() as cursor:
                cursor.execute("""
                    UPDATE salon_user
                    SET password = %s
                    WHERE user_id = %s
                """, (new_hashed_str, current_user.id))
                db.db_conn().commit()

            flash("Password changed successfully.", "success")
            log_user_action(current_user.id, "Changed password")
            return redirect(url_for('user_bp.profile'))

        except Exception as e:
            print("Password update error:", e)
            flash("An error occurred while updating your password.", "danger")

    return render_template('change_password.html', form=form)

#user log page
@user_bp.route('/user_logs')
@login_required
def user_logs():
    if current_user.user_type != 'admin':
        flash("Unauthorized access", "danger")
        return redirect(url_for('main_bp.home'))

    with db.get_cursor() as cursor:
        cursor.execute("""
            SELECT ul.log_id, u.user_name, ul.action, ul.timestamp
            FROM user_log ul
            JOIN salon_user u ON ul.user_id = u.user_id
            ORDER BY ul.timestamp DESC
            LIMIT 100
        """)
        logs = cursor.fetchall()

    return render_template('user_logs.html', logs=logs)

# use code to activate
@user_bp.route('/activate', methods=['GET', 'POST'])
@login_required
def activate_professional():
    if current_user.user_type != 'professional' or current_user.active:
        return redirect(url_for('user_bp.profile'))

    form = ActivationForm()
    if form.validate_on_submit():
        code = form.invite_code.data.strip()
        if InviteCode.verify_code(code):
            new_speciality = InviteCode.get_speciality(code)

            pay_rate = 15.75
            if new_speciality == 'manager':
                pay_rate = 25.00

            with db.get_cursor() as cursor:
                cursor.execute("""
                    UPDATE salon_user
                    SET active = TRUE, speciality = %s, pay_rate = %s
                    WHERE user_id = %s
                """, (new_speciality,  pay_rate, current_user.id))
                db.db_conn().commit()

            InviteCode.use_code(code)
            flash("Account activated successfully!", "success")
            return redirect(url_for('user_bp.profile'))
        else:
            flash("Invalid code", "danger")

    return render_template('activate.html', form=form)
