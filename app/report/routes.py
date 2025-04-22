from flask import render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from models.database import db
from . import report_bp
from .forms import AddReportForm, ModifyReportForm 


@report_bp.route('/reports/<int:prof_id>')
def view_reports(prof_id):
    '''
    Displays all reports for a given professional
    '''

    reports = db.get_prof_reports(prof_id)
    # find a way to fetch username of prof using reports list
    prof_name = reports[0]

    return render_template('reports.html', prof_name = prof_name, reports=reports)

    
@report_bp.route('/reports/<int:prof_id>/add', methods=['GET', 'POST'])
def add_report(prof_id):
    '''
    Displays all reports for a given professional and
    allow user to create a new report if they have/had appointment with professional
    '''
    reports = db.get_prof_reports(prof_id)
    prof_name = reports[0]

