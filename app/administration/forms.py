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
    speciality = StringField('Speciality', validators=[Length(max=100)]) 
    access_level = StringField('Access Level', validators=[DataRequired(), NumberRange(min=1, max=5)]) 
    pay_rate = StringField('Pay Rate', validators=[DataRequired(), NumberRange(min=0)])
    submit = SubmitField('Modify')

class AddMemberForm(FlaskForm):
    user_type = SelectField('User Type', choices=[('client', 'Client'), ('professional', 'Professional')])
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=50)])
    password = StringField('Password', validators=[DataRequired(), Length(min=6, max=50)])
    email = StringField('Email', validators=[Email(), DataRequired(), Length(min=3, max=50)])
    phone = StringField('Phone', validators=[DataRequired(), Length(min=10, max=15)])
    address = StringField('Address', validators=[DataRequired(), Length(min=3, max=50)])
    age = StringField('Age', validators=[DataRequired(), NumberRange(min=7, max=100)])
    speciality = StringField('Speciality', validators=[Length(max=100)])  
    access_level = StringField('Access Level', validators=[DataRequired(), NumberRange(min=1, max=5)]) 
    pay_rate = StringField('Pay Rate', validators=[DataRequired(), NumberRange(min=0)]) 
    submit = SubmitField('Add')
