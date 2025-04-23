'''
'''
class appoint_obj():
    def __init__(self, **details):
        self.appt_id = details.appointment_id
        self.status = details.status
        self.approved = details.approved
        self.date = details.date_appoint
        self.slot = details.slot
        self.venue = details.venue
        self.consumer_id = details.consumer_id
        self.provider_id = details.provider_id
        self.consumer_name = details.consumer_name
        self.provider_name = details.provider_name
        self.service_duration = details.nber_service_duration
        self.price = details.price

    def __str__(self):
        return f"""
                <p>Customer: {self.consumer_name} [id: {self.consumer_id}]</p>
                <p>Professional: {self.provider_name} [id: {self.provider_id}]</p>
                <p>Date: {self.date} </p>
                <p>Slot: {self.slot} </p>
                <p>Status: {self.status} </p>
                """
    def __fulldetails__(self):
        return f"""
            <p>appt ID: {self.appt_id} </p>
            {self.__str__()}
            <p>Venue {self.venue} </p>
            <p>Service duration {self.service_duration} </p>
            <p>Price: {self.price} </p>
            """
