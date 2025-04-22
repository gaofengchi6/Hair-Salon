from models.database import db

class Admin:
    def __init__(self, admin_id):
        self.admin_id = admin_id

    def delete_member(self, member_id):
        try:
            with db.get_cursor() as cursor:
                cursor.execute("DELETE FROM salon_user WHERE user_id = %s", (member_id,))
                db.db_conn().commit()
                return True
        except Exception as e:
            return False

    def warn_member(self, member_id):
        try:
            query = "UPDATE salon_user SET warnings = warnings + 1 WHERE user_id = %s"
            with db.get_cursor() as cursor:
                cursor.execute(query, (member_id,))
                db.db_conn().commit()
                return True
        except Exception as e:
            print("Error warning member:", e)
            return False

    def delete_appointment(self, appointment_id):
        try:
            with db.get_cursor() as cursor:
                cursor.execute("DELETE FROM appointments WHERE appointment_id = %s", (appointment_id,))
                db.db_conn().commit()
                return True
        except Exception as e:
            print("Error deleting appointment:", e)
            return False

    def delete_report(self, report_id):
        try:
            with db.get_cursor() as cursor:
                cursor.execute("DELETE FROM reports WHERE report_id = %s", (report_id,))
                db.db_conn().commit()
                return True
        except Exception as e:
            print("Error deleting report:", e)
            return False
