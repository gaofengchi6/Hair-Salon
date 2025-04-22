from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, SelectField, TextAreaField, DateTimeField
from wtforms.validators import DataRequired, Length, NumberRange, Email

class EditMemberForm(FlaskForm):
    user_type = SelectField('User Type', choices=[('client', 'Client'), ('professional', 'Professional')])
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=50)])
    email = StringField('Email', validators=[Email(), DataRequired(), Length(min=3, max=50)])
    phone = StringField('Phone', validators=[DataRequired(), Length(min=10, max=15)])
    address = StringField('Address', validators=[DataRequired(), Length(min=3, max=50)])
    age = StringField('Age', validators=[DataRequired(), NumberRange(min=7, max=100)])
    submit = SubmitField('Modify')

class AddMemberForm(FlaskForm):
    user_type = SelectField('User Type', choices=[('client', 'Client'), ('professional', 'Professional')])
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=50)])
    email = StringField('Email', validators=[Email(), DataRequired(), Length(min=3, max=50)])
    phone = StringField('Phone', validators=[DataRequired(), Length(min=10, max=15)])
    address = StringField('Address', validators=[DataRequired(), Length(min=3, max=50)])
    age = StringField('Age', validators=[DataRequired(), NumberRange(min=7, max=100)])
    submit = SubmitField('Add')

class AddAppointmentForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(), Length(min=3, max=100)])
    date = DateTimeField('Date', validators=[DataRequired()])
    description = TextAreaField('Description', validators=[Length(max=500)])
    submit = SubmitField('Add Appointment')

class EditAppointmentForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(), Length(min=3, max=100)])
    date = DateTimeField('Date', validators=[DataRequired()])
    description = TextAreaField('Description', validators=[Length(max=500)])
    submit = SubmitField('Update Appointment')

class AddReportForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(), Length(min=3, max=100)])
    content = TextAreaField('Content', validators=[DataRequired(), Length(max=1000)])
    submit = SubmitField('Add Report')

class EditReportForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(), Length(min=3, max=100)])
    content = TextAreaField('Content', validators=[DataRequired(), Length(max=1000)])
    submit = SubmitField('Update Report')