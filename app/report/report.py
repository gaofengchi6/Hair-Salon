from datetime import date

class Report:
    def __init__(self, report_id, appointment_id, report_message, report_date, writer_id):
        self.report_id = report_id
        self.appointment_id = appointment_id
        self.report_message = report_message
        self.report_date = report_date
        self.writer_id = writer_id
        

    def __str__(self):
        return f'Message: {self.message}, Date: {self.report_date}, From: {self.writer_name}'