'''
'''
class appoint_obj():
    def __init__(self, **details):
        self.appt_id = details.get("appointment_id")
        self.status = details.get("status")
        self.approved = details.get("approved") if details.get("approved") else "requested"
        self.date = details.get("appt_date")
        self.slot = details.get("slots")
        self.venue = details.get("venue")
        self.consumer_id = details.get("consumer_id")
        self.provider_id = details.get("provider_id")
        self.consumer_name = details.get("consumer_name")
        self.provider_name = details.get("provider_name")
        self.service_duration = details.get("duration")
        self.price = details.get("price")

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
            <p>status: {self.approved} </p>
            {self.__str__()}
            <p>Venue {self.venue} </p>
            <p>Service duration {self.service_duration} </p>
            <p>Price: {self.price} </p>
            """
