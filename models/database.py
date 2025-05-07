import psycopg2
import os
# from .data_classes import 
from config import Config 


class Database:
    def __init__(self, autocommit=True):
        self.__connection = self.__connect()
        self.__connection.autocommit = autocommit
        
    def __connect(self):
        try:
            print("Trying to connect to:", Config.DB_NAME, Config.DB_USER, Config.DB_HOST)
            conn = psycopg2.connect(
                dbname=Config.DB_NAME,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD,
                host=Config.DB_HOST,
                port=Config.DB_PORT
            )
            return conn
        except Exception as e:
            print(e)
            return None

    def __reconnect(self):
        try:
            self.close()
        except psycopg2.Error as f:
            pass
        self.__connection = self.__connect()

    def  db_conn (self): 
        return self.__connection

    def close(self):
        '''Closes the connection'''
        if self.__connection is not None:
            self.__connection.close()
            self.__connection = None

    def get_cursor(self):
            for i in range(3):
                try:
                    return self.__connection.cursor()
                except Exception as e:
                    self.__reconnect()

    def __run_file(self, file_path):
        statement_parts = []
        with self.__connection.cursor() as cursor:
            with open(file_path, 'r') as f:
                for line in f:
                    if line[:2]=='--': continue
                    statement_parts.append(line)
                    if line.strip('\n').strip('\n\r').strip().endswith(';'):
                        statement = "".join( statement_parts).strip().rstrip(';')
                        if statement:
                            try:
                                cursor.execute(statement)
                            except Exception as e:
                                print(e)
                        statement_parts = []

    def run_sql_script(self, sql_filename):
        if os.path.exists(sql_filename):
            self.__connect()
            self.__run_file(sql_filename)
            # self.close()
        else:
            print('Invalid Path')
 

    def get_all_records(self, table):
        '''Returns a list of all records from table'''
        qry=f"""
            SELECT * FROM {table}
            """
        self.cursor = self.get_cursor()

        try:
            self.cursor.execute(qry)
            results = self.cursor.fetchall()
            return results
        except Exception as e:
            print(e)
        if self.cursor:
            self.cursor.close()
        self.close()

    # --------------------
    def get_all_records_condition(self, table, cond):
        '''Returns a list of all records from table under a condition'''
        qry=f"""
            SELECT * FROM {table} WHERE {cond}
            """
        self.cursor = self.get_cursor()

        try:
            self.cursor.execute(qry)
            results = self.cursor.fetchall()
            return results
        except Exception as e:
            print(e)
        if self.cursor:
            self.cursor.close()
        self.close()
        
    # --------------------
    def get_single_record(self, table, col_name, cond):
        '''Returns an object based on the provided condition'''
        self.cursor = self.get_cursor()
        
        if isinstance(cond, str):
            cond = f"'{cond}'"
        qry = f"""
            SELECT * FROM {table} WHERE {col_name}={cond}
            """

        try:
            self.cursor.execute(qry)
            return self.cursor.fetchone()
        except Exception as e:
            print(e)
        if self.cursor:
            self.cursor.close()
        self.close()
    # ---------------------  

    def insert_into_table(self, table, **values):
        '''
        Add an set of record to a specific table in the database
        '''
        print("we are in the insert")
        self.cursor = self.get_cursor()
        columns=", ".join(values.keys())
        placeholder =",".join(["%s"] * len(values))
        input_values=list(values.values())

        qry= f"""
            INSERT INTO {table}({columns})
            VALUES ({placeholder})
            """
        try:
            self.cursor.execute(qry, input_values)
            print("we are executing")
            self.__connection.commit()
        except Exception as e:
            print(e)
        if self.cursor:
            self.cursor.close()
        self.close()

    def get_nber_of_records(self, table):
        self.cursor=self.get_cursor()
        qry=f"""
            SELECT COUNT(*) FROM {table}
            """

        try:
            self.cursor.execute(qry)
            return self.cursor.fetchone()
        except Exception as e:
            print(e)
        if self.cursor:
            self.cursor.close()
        self.close()

    def update_table(self, table, col, new_val, id_col, cond):
        # Convert new_val to appropriate type
        if isinstance(new_val, int):
            new_val = str(new_val)
        else:
            new_val = f"'{new_val}'"
            
        if isinstance(cond, int):
            cond = str(cond)
        else:
            cond = f"'{cond}'"
            
        qry = f"""
            UPDATE {table} 
            SET {col} = {new_val} 
            WHERE {id_col} = {cond}
        """
        
        with self.get_cursor() as self.cursor:
            try:
                self.cursor.execute(qry)
            except Exception as e:
                print(f"Error updating table: {e}")
        if self.cursor:
            self.cursor.close()
        self.close()

    def delete_from_table(self, table, col, cond):
        if isinstance(cond, int):
            cond = str(cond)
        else:
            cond = f"'{cond}'"
        qry = f"""
            delete from {table} where {col} = {cond}
        """
        # print(f"Executing query: {qry}")
        with self.get_cursor() as self.cursor:
            try:
                # print(f"Executing query: {qry}")
                self.cursor.execute(qry)
                self.__connection.commit()
            except Exception as e:
                print(f"Error updating table: {e}")
        if self.cursor:
            self.cursor.close()
        self.close()


    def get_salon_employees(self):
        qry=f"select user_name from salon_user where user_type = 'professional'"
        with self.get_cursor() as self.cursor:
            try:
                self.cursor.execute(qry)
                return self.cursor.fetchall()
            except Exception as e:
                print(f"Error updating table: {e}")
        if self.cursor:
            self.cursor.close()
        self.close()

    def get_single_value(self, table, col_name, cond, value_col):
        '''Returns an value based on the provided condition'''
        self.cursor = self.get_cursor()
        
        if isinstance(cond, str):
            cond = f"'{cond}'"
        qry = f"""
            SELECT {value_col} FROM {table} WHERE {col_name}={cond}
            """

        try:
            self.cursor.execute(qry)
            return self.cursor.fetchone()
        except Exception as e:
            print(e)
        if self.cursor:
            self.cursor.close()
        self.close()

    def get_records_with_condition(self, table, **kwargs):
        '''
        Returns a list of records from a table based on the provided conditions.
        kwargs would be in the form of column_name=value
        '''
        self.cursor = self.get_cursor()
        
        conditions = " AND ".join([f"{k}='{v}'" for k, v in kwargs.items()])
        print(conditions)
        qry = f"SELECT * FROM {table} WHERE {conditions}"
        
        try:
            self.cursor.execute(qry)
            return self.cursor.fetchall()
        except Exception as e:
            print(e)
        if self.cursor:
            self.cursor.close()
        self.close()
        
    def get_prof_reports(self, prof_id):
        '''Returns a list of reports based on the provided prof_id'''
        qry = f'''
                SELECT r.report_id, r.appointment_id, r.report_message, r.date_report, r.writer_id
                FROM salon_report r
                JOIN salon_appointment a ON r.appointment_id = a.appointment_id
                WHERE a.provider_id = %s
                ORDER BY r.date_report DESC
                '''
                
        from app.report.report import Report
        with self.__connection.cursor() as curr:
            try:
                curr.execute(qry, (prof_id,))
                res = curr.fetchall()
                reports = [Report(*r) for r in res]
                return reports
            except Exception as e:
                print(e)
                return []

    def has_appointment(self, client_id, prof_id):
        '''Check if client has appointment with professional'''
        qry = f'select 1 from salon_appointment where consumer_id = {client_id} and provider_id = {prof_id}'
        with self.__connection.cursor() as curr:
            try:
                curr.execute(qry)
                return curr.fetchone() is not None
            except Exception as e:
                print(e)
                return []
    
    def add_report(self, appt_id, writer_id, message):
        '''Add a new report into the database'''
        qry = '''
            insert into salon_report (appointment_id, writer_id, report_message)
            values (%s, %s, %s)
        '''
        with self.__connection.cursor() as curr:
            try:
                curr.execute(qry, (appt_id, writer_id, message))
            except Exception as e:
                print(e)

    def get_report_by_id(self, report_id):
        ''' Return a Report object using the report_id '''
        from app.report.report import Report
        qry = 'select report_id, appointment_id, report_message, date_report, writer_id from salon_report where report_id = %s'
        with self.__connection.cursor() as curr:
            curr.execute(qry, (report_id,))
            row = curr.fetchone()
            return Report(*row) if row else None


    def update_report(self, report_id, new_message):
        ''' Update the message field for a report '''
        qry = 'update salon_report set report_message = %s where report_id = %s'
        with self.__connection.cursor() as curr:
            try:
                curr.execute(qry, (new_message, report_id))
            except Exception as e:
                print(e)

    def get_profs_list(self):
        '''Returns a list of all professionals'''
        from app.user.user import User
        qry = '''
        select user_id, user_name, password, email, 
        age, speciality, user_type, access_level, 
        phone_number, address, user_image, active, 
        pay_rate from salon_user where user_type='professional'
        '''
        with self.__connection.cursor() as curr:
            try:
                curr.execute(qry)
                res = curr.fetchall()
                profs = [User(*r) for r in res]
                return profs
            except Exception as e:
                print(e)
                return []
    
    def delete_report(self, report_id):
        '''
        Deletes a report based on report_id.
        '''
        qry = '''
        DELETE FROM salon_report
        WHERE report_id = %s
        '''
        with self.__connection.cursor() as curr:
            try:
                curr.execute(qry, (report_id,))
                self.__connection.commit()
            except Exception as e:
                print(e)
                
    def get_appointment_id(self, client_id, prof_id):
        '''
        Returns the appointment_id for a given client-provider pair.
        Assumes one appointment, or returns the first one found.
        '''
        qry = '''
            SELECT appointment_id
            FROM salon_appointment
            WHERE consumer_id = %s AND provider_id = %s
            LIMIT 1
        '''
        with self.__connection.cursor() as curr:
            try:
                curr.execute(qry, (client_id, prof_id))
                row = curr.fetchone()
                return row[0] if row else None
            except Exception as e:
                print("Error in get_appointment_id:", e)
                return None
    
    def get_latest_appointment_for_provider(self, prof_id):
        qry = '''
        SELECT appointment_id
            FROM salon_appointment
        WHERE provider_id = %s
        ORDER BY appointment_date DESC
        LIMIT 1
        '''
        with self.__connection.cursor() as curr:
            try:

                curr.execute(qry, (prof_id,))
                row = curr.fetchone()
                return row[0] if row else None
            except Exception as e:
                print(e)

import pdb
db = Database()
if __name__ == '__main__':
    db.run_sql_script('./database.sql')
