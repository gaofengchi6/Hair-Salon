from models.database import db
class Admin:
    def __init__(self, admin_id):
        self.admin_id = admin_id

    def delete_member(self, member_user_name):
        try:
            with db.get_cursor() as cursor:
                cursor.execute("DELETE FROM salon_user WHERE user_name = %s", (member_user_name,))
                db.db_conn().commit()
                return True
        except Exception as e:
            print(f"Error deleting member by username: {e}")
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

    def get_all_members():
        try:
            with db.get_cursor() as cursor:
                cursor.execute("SELECT * FROM salon_user")
                members = cursor.fetchall()
                columns = [col[0] for col in cursor.description]  # Get column names
                return [dict(zip(columns, member)) for member in members]  # Convert to dictionaries
        except Exception as e:
            print("Error fetching members:", e)
            return []

    @staticmethod
    def get_user_info(user_id):
        if not user_id:  # Handle cases where user_id is None
            return None
        try:
            with db.get_cursor() as cursor:
                cursor.execute("SELECT user_type, access_level FROM salon_user WHERE user_id = %s", (user_id,))
                result = cursor.fetchone()
                if result:
                    return {'user_type': result[0], 'access_level': result[1]}  # Return as dictionary
                return None
        except Exception as e:
            print("Error fetching user info:", e)
            return None

    def get_id():
        try:
            with db.get_cursor() as cursor:
                cursor.execute("SELECT user_id FROM salon_user WHERE email = %s", ('current_user_email',))
                result = cursor.fetchone()
                return result['user_id'] if result else None
        except Exception as e:
            print("Error fetching user ID:", e)
            return None
    def create_member(user_name, password, email, user_type, phone_number, address, age, speciality, access_level, pay_rate):
        try:
            with db.get_cursor() as cursor:
                cursor.execute("""
                    INSERT INTO salon_user (user_name, password, email, user_type, phone_number, address, age, speciality, access_level, pay_rate)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, (user_name, password, email, user_type, phone_number, address, age, speciality, access_level, pay_rate))
                db.db_conn().commit()
                return True
        except Exception as e:
            print("Error creating member:", e)
            return False
        
    def update_member(username, email, user_type, phone_number, address, age, speciality, access_level, pay_rate):
        try:
            with db.get_cursor() as cursor:
                cursor.execute("""
                    UPDATE salon_user
                    SET user_name = %s,
                        email = %s,
                        user_type = %s,
                        phone_number = %s,
                        address = %s,
                        age = %s,
                        speciality = %s,
                        access_level = %s,
                        pay_rate = %s
                    WHERE user_name = %s
                """, (username, email, user_type, phone_number, address, age, speciality, access_level, pay_rate, username))
                db.db_conn().commit()
                return True
        except Exception as e:
            print(f"Error updating member: {e}")
            return False
    
    def add_user_warning(user_id, warning_message, issued_by):
        qry = '''INSERT INTO user_warning (user_id, warning_message, issued_by)
                VALUES (%s, %s, %s)'''
        curr = db.get_cursor()
        curr.execute(qry, (user_id, warning_message, issued_by))
        db.db_conn().commit()
    def get_user_warnings(user_id):
        qry = '''SELECT warning_message, warning_date FROM user_warning
                WHERE user_id = %s ORDER BY warning_date DESC'''
        curr = db.get_cursor()
        curr.execute(qry, (user_id,))
        results = curr.fetchall()
        return results



