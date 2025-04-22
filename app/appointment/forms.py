from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, DateField, DateTimeField, IntegerField, SubmitField
from wtforms.validators import DataRequired, NumberRange
#import a database object

class appt_forms(FlaskForm):
    status = SelectField(label="status:", choices=["open", "closed", "cancelled"], validators=[DataRequired()])
    venue = SelectField(label="venue:", choices=["room1", "room2", "room3", "chair1", "chair2", "chair3", "chair4", "chair5"], validators=[DataRequired()])
    appt_date = DateField('date:', format="%Y-%m-%d", validators=[DataRequired(), NumberRange(min=30, max=120)])
    slots = SelectField(label="slots:", choices=[], validators=[DataRequired()])
    attendee = SelectField(label="attendee:", choices=["emp1", "emp2"], validators=[DataRequired()])
    #do i get the list of slots or attendeed and employees from the database?
    service_name = SelectField(label="service_name:", choices=["dreads retwist", "buzzcut", "braids", "twisting", ""], validators=[DataRequired()])
    duration = DateTimeField(label="dur", validators=[DataRequired()])
    price = IntegerField(label="price:", validators=[DataRequired(), NumberRange(min=10, max=2500)])
    submit = SubmitField('Create Appointment')


class modify_appt(FlaskForm):
    ''