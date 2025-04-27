from flask_wtf import FlaskForm
from wtforms import SelectField, DateField, DateTimeField, IntegerField, SubmitField
from wtforms.validators import DataRequired, NumberRange
#import a database object
from models.database import Database
from datetime import datetime, date

db = Database()
employees = db.get_salon_employees()
class appt_forms(FlaskForm):
    filter = SelectField(label="filter:", choices=employees, validators=[DataRequired()])
    status = SelectField(label="status:", choices=["open", "closed", "cancelled"], validators=[DataRequired()])
    venue = SelectField(label="venue:", choices=["room1", "room2", "room3", "chair1", "chair2", "chair3", "chair4", "chair5"], validators=[DataRequired()])
    appt_date = DateField('date:', format="%Y-%m-%d", validators=[DataRequired()])
    slots = SelectField(label="slots:", choices=[], validators=[DataRequired()])
    attendee = SelectField(label="attendee:", choices=["emp1", "emp2"], validators=[DataRequired()])
    service_name = SelectField(label="service_name:", choices=["dreads retwist", "buzzcut", "braids", "twisting", ""], validators=[DataRequired()])
    duration = IntegerField(label="dur", validators=[DataRequired()])
    price = IntegerField(label="price:", validators=[DataRequired(), NumberRange(min=10, max=2500)])
    submit = SubmitField('Create Appointment')


class modify_appt(FlaskForm):
    filter = SelectField(label="filter:", choices=employees, validators=[DataRequired()])
    status = SelectField(label="status:", choices=["open", "closed", "cancelled"], validators=[DataRequired()])
    venue = SelectField(label="venue:", choices=["room1", "room2", "room3", "chair1", "chair2", "chair3", "chair4", "chair5"], validators=[DataRequired()])
    appt_date = DateField('date:', format="%Y-%m-%d", validators=[DataRequired()])
    slots = SelectField(label="slots:", choices=[], validators=[DataRequired()])
    attendee = SelectField(label="attendee:", choices=["emp1", "emp2"], validators=[DataRequired()])
    service_name = SelectField(label="service_name:", choices=["dreads retwist", "buzzcut", "braids", "twisting", ""], validators=[DataRequired()])
    duration = IntegerField(label="dur", validators=[DataRequired()])
    price = IntegerField(label="price:", validators=[DataRequired(), NumberRange(min=10, max=2500)])
    submit = SubmitField('Modify Appointment')

    def __init__(self,formdata=None, **old_appt):
        super().__init__(formdata)
        # old_appt is probably a list not a dctionary
        if old_appt:
            # self.filter = SelectField(label="filter:", choices=employees, validators=[DataRequired()])
            self.status.data = old_appt.get('status')
            self.venue.data = old_appt.get('venue')
            self.appt_date.data = old_appt.get('appt_date')
            self.slots.data = old_appt.get('slots')
            self.attendee.data = old_appt.get('attendee')
            self.service_name.data = old_appt.get('service_name')
            self.duration.data = old_appt.get('duration')
            self.price.data = old_appt.get('price')

            # old_date = old_appt.get('appt_date')
            # if isinstance(old_date, str):
            #     self.appt_date.data = datetime.strptime(old_date, "%Y-%m-%d").date()
            # elif isinstance(old_date, int):
            #     self.appt_date.data = datetime.strptime(old_date, "%Y-%m-%d").date()