from models.database import db
#Class to create invite code
class InviteCode:
    @staticmethod
    def verify_code(code):
        query = """
            SELECT code, speciality, max_uses, used_count, active
            FROM invite_code
            WHERE code = %s
        """
        with db.get_cursor() as cursor:
            cursor.execute(query, (code,))
            result = cursor.fetchone()
            if not result:
                return False
            _, speciality, max_uses, used_count, active = result
            return active and used_count < max_uses and speciality in ['manager', 'Hair-dresser', 'assistant']
    #consume code
    @staticmethod
    def use_code(code):
        query = """
            UPDATE invite_code
            SET used_count = used_count + 1
            WHERE code = %s
        """
        with db.get_cursor() as cursor:
            cursor.execute(query, (code,))
            db.db_conn().commit()
    #get code speciality
    @staticmethod
    def get_speciality(code):
        query = "SELECT speciality FROM invite_code WHERE code = %s"
        with db.get_cursor() as cursor:
            cursor.execute(query, (code,))
            result = cursor.fetchone()
            return result[0] if result else None


