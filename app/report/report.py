from datetime import date

class Report:
    def __init__(self, report_id, provider_id, consumer_id, message, report_date):
        self.report_id = report_id
        self.provider_id = provider_id
        self.consumer_id = consumer_id
        self.message = message
        self.report_date = report_date

    def __str__(self):
        return f'Message: {self.message}, Date: {self.report_date}'