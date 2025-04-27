from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, FileField, IntegerField
from wtforms.validators import DataRequired, Email, Length, NumberRange, Optional

class RegistrationForm(FlaskForm):
    user_name = StringField('Username', validators=[DataRequired(), Length(min=2, max=15)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    user_type = SelectField('User Type', choices=[('client', 'Client'), ('professional', 'Professional')])
    invite_code = StringField('Invite Code', validators=[Optional()])  # Optional for non-professionals
    submit = SubmitField('Sign Up')

class LoginForm(FlaskForm):
    user_name = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class ProfileUpdateForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    phone_number = StringField('Phone Number', validators=[Length(max=15)])
    address = StringField('Address', validators=[Length(max=30)])
    user_image = FileField('Update Profile Picture')  
    submit = SubmitField('Update Profile')
    
class CreateInviteForm(FlaskForm):
    user_type = SelectField('User Type', choices=[('professional', 'Professional'), ('client', 'Client')], validators=[DataRequired()])
    max_uses = IntegerField('Max Uses', validators=[DataRequired(), NumberRange(min=1)])
    submit = SubmitField('Create Invite')
