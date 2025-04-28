from datetime import date

class Report:
    def __init__(self, report_id, appointment_id, message, report_date, writer_name, writer_type):
        self.report_id = report_id
        self.appointment_id = appointment_id
        self.message = message
        self.report_date = report_date
        self.writer_name = writer_name
        self.writer_type = writer_type

    def __str__(self):
        return f'Message: {self.message}, Date: {self.report_date}, From: {self.writer_name}'