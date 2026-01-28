# prg-grp3-ADESHINA 

## Links 

## Name
Hair salon appointment management website

## Description
Our website aims to provides visitors and member users with a web platform to communicate among themselves through managing appointments and reports
Text file detailing the content of your project and how to run your program(s)

Non-member users can:
    - See all professionals
    - See professional reviews
    - Not create an appointment

For a professional to be considered active, you need an invide code given by the admin super to prove your working status

member users are:
    Members: a registered user (either a client or a service provider)
    Admin_user: They can add/delete/block/warn users in Members type
    Admin_Appoint: manages appointment and their reports
    Admin_super: manages all the user

reports are made for a professional:
    clients can make a report if they have an appointment with professional
    clients can make multiple reports for a professional
    a professional can respond to the reports
    clients can see all reports made for a professional

appointments can be made my a logged in user/professional/appoint_admin/superuser
    - if any of the logged in user type listed above, you allowed to see the details of the appointment nor modify the appt
    - you can sort and filter the appointments

## Features
- A logged in user can see their name at the top of the page
- When an appoinment is being modified, values from the old appointment are populated
- The price of your service is automatically set after picking your service of choice
- The slot is generated based on the day of the week that was chosen
- The slots are created based on our opening hours
- We have a user log to see you activity
- Javascript for date validation: an alert is sent when you pick a closing day
