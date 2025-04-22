from datetime import date

class Report:
    def __init__(self, report_id, prof_id, client_id, message, report_date):
        self.report_id = report_id
        self.prof_id = prof_id
        self.client_id = client_id
        self.message = message
        self.report_date = report_date

    def __str__(self):
        return f'Message: {self.message}, Date: {self.report_date}'