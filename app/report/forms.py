from flask_wtf import FlaskForm
from wtforms import TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length

class AddReportForm(FlaskForm):
    report_message = TextAreaField('Report Message', validators=[
        DataRequired(message="Report message field is required for submission"),
        Length(min=3, max=255, message="Please keep messages between 3 to 255 characters long")
    ])
    submit = SubmitField('submit')


class ModifyReportForm(FlaskForm):
    report_message = TextAreaField('Report Message', validators=[
        DataRequired(message="Report message field is required for submission"),
        Length(min=3, max=255, message="Please keep messages between 3 to 255 characters long")
    ])
    submit = SubmitField('edit')
