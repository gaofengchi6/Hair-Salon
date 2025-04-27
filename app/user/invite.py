from models.database import db

class InviteCode:
    @staticmethod
    def verify_code(code):
        query = """
            SELECT code, user_type, max_uses, used_count, active
            FROM invite_code
            WHERE code = %s
        """
        with db.get_cursor() as cursor:
            cursor.execute(query, (code,))
            result = cursor.fetchone()
            if not result:
                return False
            _, user_type, max_uses, used_count, active = result
            return active and used_count < max_uses and user_type == 'professional'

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
