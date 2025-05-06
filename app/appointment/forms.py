from flask_wtf import FlaskForm
from wtforms import SelectField, DateField, IntegerField, SubmitField, RadioField
from wtforms.validators import DataRequired, NumberRange
#import a database object
from models.database import Database
from datetime import datetime

db = Database()
employees = db.get_salon_employees()
Today = datetime.today()
class appt_forms(FlaskForm):
    slot_list = []
    # def __init__(self):
    #     self.slot_list = ["12-1", "1-2", "2-3", "3-4", "4-5", "5-6"] if is_weekday() == "Monday" or self.is_weekday() == "Tuesday" else []
    #     self.slot_list = ["12-1", "1-2", "2-3", "3-4", "4-5", "5-6", "7-8", "8-9"] if is_weekday() == "Thursday" or self.is_weekday() == "Friday" else []
    #     self.slot_list = ["9-10", "10-11", "11-12", "12-1", "1-2", "2-3"] if is_weekday() == "Saturday" else []
    '''
    <p>Mon: 12pm - 6pm</p>
        <p>Tue: 12pm - 6pm</p>
        <p>Wed: Closed</p>
        <p>Thurs: 12pm - 9pm</p>
        <p>Fri: 12pm - 9pm</p>
        <p>Sat: 9am - 3pm</p>
        <p>Sun: Closed</p>'''
    # slot_list = [] if appt_forms.is_weekday() == "Wednesday" or appt_forms.is_weekday() == "Sunday" else []
    
    filter = RadioField(
        label="Filter:",
        choices=[("All", "All"), ("open", "open"), ("cancelled", "cancelled"), ("closed", "closed")],
        default="All"
    )
    sort = RadioField(
        label="Sort:",
        choices=[("Date", "Date"), ("slot", "slot"), ("professional", "professional"), ("Customer", "Customer")],
        default="Date"
    )
    status = SelectField(label="Status:", choices=["open"], validators=[DataRequired()])
    venue = SelectField(label="Venue:", choices=["room1", "room2", "room3", "chair1", "chair2", "chair3", "chair4", "chair5"], validators=[DataRequired()])
    appt_date = DateField('Date:', format="%Y-%m-%d", validators=[DataRequired(), NumberRange(min=Today.year, max=Today.year + 1), NumberRange(min=Today.month, max=12), NumberRange(min=Today.day, max=31)])
    # should check if the is a valid one when creating the appointment
    # should respenct the opening days and hours of the salon
    slots = SelectField(label="Slots:", choices=slot_list, validators=[DataRequired()])
    attendee = SelectField(label="Attendee:", choices=[(emp[0], emp[0]) for emp in employees], validators=[DataRequired()])
    service_name = SelectField(label="Service:", choices=["dreads retwist", "buzzcut", "braids", "twisting", "blowdry", "bald core", "dyeing"], validators=[DataRequired()])
    duration = IntegerField(label="Duration (min):", validators=[DataRequired(), NumberRange(min=10, max=150)])
    price = IntegerField(label="Price:", validators=[DataRequired(), NumberRange(min=10, max=2500)])
    submit = SubmitField('Create Appointment')

    def is_weekday(self):
        try:
            if self.appt_date.data:
                chosen_date = self.appt_date.data
                return chosen_date.strftime('%A')  # Returns the day of the week as a string
        except Exception as e:
            print(f"Error in is_weekday: {e}")
            return None
        return None
    
    def update_slot_list(self):
        """Update the slot list based on the selected date."""
        self.slot_list = ["12-1", "1-2", "2-3", "3-4", "4-5", "5-6"] if self.is_weekday() == "Monday" or self.is_weekday() == "Tuesday" else []
        self.slot_list = ["12-1", "1-2", "2-3", "3-4", "4-5", "5-6", "7-8", "8-9"] if self.is_weekday() == "Thursday" or self.is_weekday() == "Friday" else []
        self.slot_list = ["9-10", "10-11", "11-12", "12-1", "1-2", "2-3"] if self.is_weekday() == "Saturday" else []
        # if it does not upfate the fields in the form then we need to do it manually

    



class modify_appt(FlaskForm):
    filter = RadioField(label="filter:", choices=[("All", "All"), ("Open", "Open"), ("Cancelled", "Cancelled"), ("Closed", "Closed")], default="All", validators=[DataRequired()])
    sort = RadioField(label="sort:", choices=[("Date", "Date"), ("slot", "slot"), ("professional", "professional"), ("Customer", "Customer")], default="Date", validators=[DataRequired()])
    # is status even needed.. i thought it was to tell if its approved or not
    status = SelectField(label="status:", choices=["open", "closed", "cancelled"], validators=[DataRequired()])
    venue = SelectField(label="venue:", choices=["room1", "room2", "room3", "chair1", "chair2", "chair3", "chair4", "chair5"], validators=[DataRequired()])
    appt_date = DateField('date:', format="%Y-%m-%d", validators=[DataRequired()])
    slots = SelectField(label="slots:", choices=["7-8", "8-9", "9-10"], validators=[DataRequired()])
    attendee = SelectField(label="attendee:", choices=[(emp[0], emp[0]) for emp in employees], validators=[DataRequired()])
    service_name = SelectField(label="service_name:", choices=["dreads retwist", "buzzcut", "braids", "twisting", "blowdry", "bald core", "dyeing"], validators=[DataRequired()])
    duration = IntegerField(label="dur(min)", validators=[DataRequired(), NumberRange(min=10, max=150)])
    price = IntegerField(label="price:", validators=[DataRequired(), NumberRange(min=10, max=2500)])
    submit = SubmitField('Modify Appointment')

    # what if the old_Appt does not have some of the valeus since it come from the db
    # best to create some emplyt default values
    def __init__(self,formdata=None, **old_appt):
        super().__init__(formdata)
        if old_appt:
            self.status.data = old_appt.get('status')
            self.venue.data = old_appt.get('venue')
            self.appt_date.data = old_appt.get('date_appoint')
            self.slots.data = old_appt.get('slot')
            self.attendee.data = old_appt.get('attendee')
            self.service_name.data = old_appt.get('service_name')
            self.duration.data = old_appt.get('service_duration')
            self.price.data = old_appt.get('price')
