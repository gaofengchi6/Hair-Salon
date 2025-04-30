<<<<<<< HEAD



=======
from flask_wtf import FlaskForm
from wtforms import HiddenField, PasswordField, StringField, SubmitField, SelectField, IntegerField, FloatField
from wtforms.validators import DataRequired, Length, NumberRange, Email

class EditMemberForm(FlaskForm):
    user_type = SelectField('User Type', choices=[('client', 'Client'), ('professional', 'Professional'), ('admin', 'Admin')])
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=50)])
    email = StringField('Email', validators=[Email(), DataRequired(), Length(min=3, max=50)])
    phone = StringField('Phone', validators=[DataRequired(), Length(min=10, max=15)])
    address = StringField('Address', validators=[DataRequired(), Length(min=3, max=50)])
    age = IntegerField('Age', validators=[DataRequired(), NumberRange(min=7, max=100)])  # Changed to IntegerField
    speciality = StringField('Speciality', validators=[Length(max=100)]) 
    access_level = IntegerField('Access Level', validators=[DataRequired(), NumberRange(min=1, max=5)])  # Changed to IntegerField
    pay_rate = FloatField('Pay Rate', validators=[DataRequired(), NumberRange(min=0)]) 
    csrf_token = HiddenField('CSRF Token')
    submit = SubmitField('Modify')

class AddMemberForm(FlaskForm):
    user_type = SelectField('User Type', choices=[('client', 'Client'), ('professional', 'Professional'), ('admin', 'Admin')])
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=50)])
    password = StringField('Password', validators=[DataRequired(), Length(min=6, max=50)])
    email = StringField('Email', validators=[Email(), DataRequired(), Length(min=3, max=50)])
    phone = StringField('Phone', validators=[DataRequired(), Length(min=10, max=15)])
    address = StringField('Address', validators=[DataRequired(), Length(min=3, max=50)])
    age = IntegerField('Age', validators=[DataRequired(), NumberRange(min=7, max=100)])  # Changed to IntegerField
    speciality = StringField('Speciality', validators=[Length(max=100)])  
    access_level = IntegerField('Access Level', validators=[DataRequired(), NumberRange(min=1, max=5)])  # Changed to IntegerField
    pay_rate = FloatField('Pay Rate', validators=[DataRequired(), NumberRange(min=0)])  # Changed to FloatField
    submit = SubmitField('Add')

class MemberForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    member_type = SelectField('Type', choices=[('client', 'Client'), ('professional', 'Professional'), ('admin', 'Admin')])
    submit = SubmitField('Save Member')
>>>>>>> 24ad1f77266ade9da2c235d0e77d9ba1b323095f
