from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from . import user_bp
from .forms import RegistrationForm, LoginForm, ProfileUpdateForm
from .user import User  
from models.database import db

# Registration
@user_bp.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User.create_user(
            user_name=form.user_name.data,
            password=form.password.data,
            email=form.email.data,
            user_type=form.user_type.data
        )
        if user:
            flash("Registration successful! Please log in.", "success")
            return redirect(url_for('user_bp.login'))
        else:
            flash("Username or email already exists.", "danger")
    return render_template('register.html', form=form)
# Login
@user_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.get_by_username(form.user_name.data)
        if user and user.check_password(form.password.data):
            login_user(user)
            flash("Logged in successfully!", "success")
            return redirect(url_for('main_bp.home'))
        else:
            flash("Invalid credentials", "danger")
    return render_template('login.html', form=form)

# Logout
@user_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for('main_bp.home'))



# Profile
@user_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    form = ProfileUpdateForm()
    if request.method == 'GET':
        form.email.data = current_user.email
        form.phone_number.data = current_user.phone_number
        form.address.data = current_user.address
    elif form.validate_on_submit():
        try:
            with db.get_cursor() as cursor:
                cursor.execute("""
                    UPDATE salon_user
                    SET email = %s, phone_number = %s, address = %s
                    WHERE user_id = %s
                """, (form.email.data, form.phone_number.data, form.address.data, current_user.id))
                db.db_conn().commit()
                flash("Profile updated successfully", "success")
        except Exception as e:
            print("Profile update error:", e)
            flash("An error occurred updating your profile.", "danger")
    return render_template('profile.html', form=form)
