from flask import flash
from flask_wtf import FlaskForm
from wtforms import SelectField, DateField, IntegerField, SubmitField, RadioField
from wtforms.validators import DataRequired, NumberRange
#import a database object
from models.database import Database
from datetime import datetime

db = Database()


class appt_forms(FlaskForm):
    employees = db.get_salon_employees()
    Today = datetime.today()
    slot_list = []
#    still need validation for the appt_date to check if its a present date or future date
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
    status = SelectField(label="Status:", choices=["requested"], validators=[DataRequired()])
    venue = SelectField(label="Venue:", choices=["room1", "room2", "room3", "chair1", "chair2", "chair3", "chair4", "chair5"], validators=[DataRequired()])
    appt_date = DateField(
        'Date:',
        format="%Y-%m-%d",
        validators=[
            DataRequired(),
            lambda form, field: "Date cannot be in the past." if field.data and field.data < datetime.today().date() else None
        ]
    )
    slots = SelectField(label="Slots:", choices=slot_list, validators=[DataRequired()])
    attendee = SelectField(label="Attendee:", choices=[(emp[0], emp[0]) for emp in employees], validators=[DataRequired()])
    service_name = SelectField(label="Service:", choices=["dreads retwist", "buzzcut", "braids", "twisting", "blowdry", "bald core", "dyeing"], validators=[DataRequired()])
    duration = IntegerField(label="Duration (min):", validators=[DataRequired(), NumberRange(min=10, max=60)])
    price = IntegerField(label="Price:", validators=[DataRequired(), NumberRange(min=10, max=2500)])
    submit = SubmitField('Create Appointment')

    def is_weekday(self):
        try:
            if self.appt_date.data:
                chosen_date = datetime.strptime(self.appt_date.data, "%Y-%m-%d").date() if isinstance(self.appt_date.data, str) else self.appt_date.data
                return chosen_date.strftime('%A')  # Returns the day of the week as a string
        except Exception as e:
            print(f"Error in is_weekday: {e}")
            return None
        return None
   
    def update_slot_list(self):
        """Update the slot list based on the selected date."""
        weekday = self.is_weekday()
        if weekday in ["Monday", "Tuesday"]:
            self.slot_list = ["12-1", "1-2", "2-3", "3-4", "4-5", "5-6"]
        elif weekday in ["Thursday", "Friday"]:
            self.slot_list = ["12-1", "1-2", "2-3", "3-4", "4-5", "5-6", "7-8", "8-9"]
        elif weekday == "Saturday":
            self.slot_list = ["9-10", "10-11", "11-12", "12-1", "1-2", "2-3"]
        else:
            self.slot_list = []
            
        self.slots.choices = [(slot, slot) for slot in self.slot_list]


class modify_appt(FlaskForm):
    employees = db.get_salon_employees()
    Today = datetime.today()
    slot_list = []

    def set_old_fields(self, **old_appt):
        # super().__init__(formdata)
        if old_appt:
            self.status.default = old_appt.get('status')
            self.venue.default= old_appt.get('venue')
            self.appt_date.default = old_appt.get('date_appoint')
            self.slots.default = old_appt.get('slot')
            self.attendee.default = old_appt.get('attendee')
            self.service_name.default = old_appt.get('service_name')
            self.duration.default = old_appt.get('service_duration')
            self.price.default = old_appt.get('price')

    filter = RadioField(label="filter:", choices=[("All", "All"), ("Open", "Open"), ("Cancelled", "Cancelled"), ("Closed", "Closed")], default="All", validators=[DataRequired()])
    sort = RadioField(label="sort:", choices=[("Date", "Date"), ("slot", "slot"), ("professional", "professional"), ("Customer", "Customer")], default="Date", validators=[DataRequired()])
    status = SelectField(label="status:", choices=["open", "closed", "cancelled"], validators=[DataRequired()])
    venue = SelectField(label="venue:", choices=["room1", "room2", "room3", "chair1", "chair2", "chair3", "chair4", "chair5"], validators=[DataRequired()])
    appt_date = DateField(
        'Date:',
        format="%Y-%m-%d",
        validators=[
            DataRequired(),
            lambda form, field: "Date cannot be in the past." if field.data and field.data < datetime.today().date() else None
        ]
    )
    slots = SelectField(label="slots:", choices=slot_list, validators=[DataRequired()])
    attendee = SelectField(label="attendee:", choices=[(emp[0], emp[0]) for emp in employees], validators=[DataRequired()])
    service_name = SelectField(label="service_name:", choices=["dreads retwist", "buzzcut", "braids", "twisting", "blowdry", "bald core", "dyeing"], validators=[DataRequired()])
    duration = IntegerField(label="dur(min)", validators=[DataRequired(), NumberRange(min=10, max=60)])
    price = IntegerField(label="price:", validators=[DataRequired(), NumberRange(min=10, max=2500)])
    submit = SubmitField('Modify Appointment')

    # what if the old_Appt does not have some of the valeus since it come from the db
    # best to create some emplyt default values
    

    def is_weekday(self):
        try:
            if self.appt_date.data:
                chosen_date = datetime.strptime(self.appt_date.data, "%Y-%m-%d").date() if isinstance(self.appt_date.data, str) else self.appt_date.data
                return chosen_date.strftime('%A')  # Returns the day of the week as a string
        except Exception as e:
            print(f"Error in is_weekday: {e}")
            return None
        return None
   
    def update_slot_list(self):
        """Update the slot list based on the selected date."""
        weekday = self.is_weekday()
        if weekday in ["Monday", "Tuesday"]:
            self.slot_list = ["12-1", "1-2", "2-3", "3-4", "4-5", "5-6"]
        elif weekday in ["Thursday", "Friday"]:
            self.slot_list = ["12-1", "1-2", "2-3", "3-4", "4-5", "5-6", "7-8", "8-9"]
        elif weekday == "Saturday":
            self.slot_list = ["9-10", "10-11", "11-12", "12-1", "1-2", "2-3"]
        else:
            self.slot_list = []
            flash("The salon is closed on Wednesdays and Sundays.", "info")
        self.slots.choices = [(slot, slot) for slot in self.slot_list]
