import bcrypt
from flask_login import UserMixin
from models.database import db
from .invite import InviteCode

class User(UserMixin):
    def __init__(self, user_id, user_name, password_hash, email, age, speciality,
                 user_type, access_level, phone_number, address, user_image, active, pay_rate):
        self.id = user_id
        self.user_name = user_name
        self.password_hash = password_hash
        self.email = email
        self.age = age
        self.speciality = speciality
        self.user_type = user_type
        self.access_level = access_level
        self.phone_number = phone_number
        self.address = address
        self.user_image = user_image
        self.active = active
        self.pay_rate = pay_rate
    # authenticate
    def check_password(self, password):
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))
    
    # create a user
    @staticmethod
    def create_user(user_name, password, email, age=18, speciality=None,
                    user_type="client", access_level=1, invite_code=None,
                    phone_number="CSIT", address="CS", user_image="default-user.png",
                    active=True, pay_rate=15.75):

        if invite_code and InviteCode.verify_code(invite_code):
            user_type = "professional" 
            speciality = InviteCode.get_speciality(invite_code)
            access_level = 1
            active = True
            InviteCode.use_code(invite_code)
        elif user_type == 'professional':
            user_type = 'professional'
            speciality = 'Hair-dresser'
            active = False
            access_level = 1
        else:
            speciality = 'None'
            active = True

        hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

        query = """
            INSERT INTO salon_user 
            (user_name, password, email, age, speciality, user_type, access_level, phone_number, 
            address, user_image, active, pay_rate)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s) RETURNING user_id
        """
        try:
            with db.get_cursor() as cursor:
                cursor.execute(query, (user_name, hashed, email, age, speciality, user_type, access_level,
                                    phone_number, address, user_image, active, pay_rate))
                user_id = cursor.fetchone()[0]
                return User(user_id, user_name, hashed, email, age, speciality, user_type, access_level,
                            phone_number, address, user_image, active, pay_rate)
        except Exception as e:
            print("Error creating user:", e)
            return None
    # get user by username
    @staticmethod
    def get_by_username(user_name):
        query = """
            SELECT user_id, user_name, password, email, age, speciality, user_type, access_level,
                   phone_number, address, user_image, active, pay_rate
            FROM salon_user
            WHERE user_name = %s
        """
        with db.get_cursor() as cursor:
            cursor.execute(query, (user_name,))
            row = cursor.fetchone()
            return User(*row) if row else None

    # get user by id
    @staticmethod
    def get_by_id(user_id):
        query = """
            SELECT user_id, user_name, password, email, age, speciality, user_type, access_level,
                   phone_number, address, user_image, active, pay_rate
            FROM salon_user
            WHERE user_id = %s
        """
        with db.get_cursor() as cursor:
            cursor.execute(query, (user_id,))
            row = cursor.fetchone()
            return User(*row) if row else None
        
    # update a user
    @staticmethod
    def update_user(user_id, user_name, password, email, age, speciality,
                    user_type, access_level, phone_number, address, user_image, pay_rate, active=True):
        hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

        query = """
            UPDATE salon_user
            SET user_name = %s, password = %s, email = %s, age = %s,
                speciality = %s, user_type = %s, access_level = %s,
                phone_number = %s, address = %s, user_image = %s, pay_rate = %s, active = %s
            WHERE user_id = %s
        """
        try:
            with db.get_cursor() as cursor:
                cursor.execute(query, (
                    user_name, hashed, email, age, speciality, user_type, access_level,
                    phone_number, address, user_image, pay_rate, active, user_id
                ))
                db.db_conn().commit()
                return True
        except Exception as e:
            print("Error updating user:", e)
            return False
        

