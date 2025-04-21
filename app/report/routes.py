from flask import render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from models.database import db
from . import report_bp
from .forms import AddReportForm, ModifyReportForm 


@report_bp.route('/reports/<int:prof_id>', methods=['GET', 'POST'])
def view_reports(prof_id):
    '''
    Displays all reports for a given professional and
    if the user is logged in, they can submit a new report using the form.
    '''
    form = AddReportForm()
    


