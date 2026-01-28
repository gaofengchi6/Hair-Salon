from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, FileField, IntegerField
from wtforms.validators import DataRequired, Email, Length, NumberRange, Optional, EqualTo

class RegistrationForm(FlaskForm):
    user_name = StringField('Username', validators=[DataRequired(), Length(min=2, max=15)])
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=3)])
    age = IntegerField('Age', validators=[Optional(), NumberRange(min=18, max=100, message="Age must be between 18 and 100.")])
    user_type = SelectField('User Type', choices=[('client', 'Client'), ('professional', 'Professional')])
    
 
    address = StringField('Address', validators=[Optional()])
    phone_number = StringField('Phone Number', validators=[Optional(), Length(max=15)])
    invite_code = StringField('Invite Code', validators=[Optional()])
    
    submit = SubmitField('Sign Up')

    def validate(self, **kwargs):
        if not super().validate(**kwargs):
            return False

        if self.user_type.data == 'professional':
            missing = []
            if not self.age.data:
                self.age.errors.append("Age is required for professionals.")
                missing.append("age")
            if not self.address.data:
                self.address.errors.append("Address is required for professionals.")
                missing.append("address")
            if not self.phone_number.data:
                self.phone_number.errors.append("Phone number is required for professionals.")
                missing.append("phone")
            return len(missing) == 0
        return True


class LoginForm(FlaskForm):
    user_name = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class ProfileUpdateForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    phone_number = StringField('Phone Number', validators=[Length(max=15)])
    address = StringField('Address', validators=[Length(max=30)])
    age = IntegerField('Age', validators=[NumberRange(min=16, max=100)])
    user_image = FileField('Update Profile Picture')  
    submit = SubmitField('Update Profile')

    
class CreateInviteForm(FlaskForm):
    speciality = SelectField(
        'Speciality',
        choices=[('manager', 'Manager'), ('Hair-dresser', 'Hair-dresser'), ('assistant', 'Assistant')],
        validators=[DataRequired()]
    )
    max_uses = IntegerField('Max Uses', validators=[DataRequired(), NumberRange(min=1)])
    submit = SubmitField('Create Invite')


class ChangePasswordForm(FlaskForm):
    current_password = PasswordField('Current Password', validators=[DataRequired()])
    new_password = PasswordField('New Password', validators=[
        DataRequired(),
        Length(min=3, message="Password must be at least 3 characters long.")
    ])
    confirm_password = PasswordField('Confirm New Password', validators=[
        DataRequired(),
        EqualTo('new_password', message='Passwords must match.')
    ])
    submit = SubmitField('Change Password')
    
class ActivationForm(FlaskForm):
        invite_code = StringField('Enter Activation Code', validators=[DataRequired()])
        submit = SubmitField('Activate')