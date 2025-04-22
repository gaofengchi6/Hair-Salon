import psycopg2
import os
# from .data_classes import 
from config import Config 
from app.report.report import Report

class Database:
    def __init__(self, autocommit=True):
        self.__connection = self.__connect()
        self.__connection.autocommit = autocommit
        
    def __connect(self):
        try:
            return psycopg2.connect(
                dbname=Config.DB_NAME,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD,
                host=Config.DB_HOST,
                port=Config.DB_PORT
            )
        except Exception as e:
            print("Database connection error:", e)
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
            self.close()
        else:
            print('Invalid Path')
 

def get_prof_reports(self, prof_id):
    '''Returns a list of reports based on the provided prof_id'''
    qry = f'select * from salon_report where provider_id = {prof_id}'
    with self.__connection.cursor() as curr:
        try:
            curr.execute(qry)
            res = curr.fetchall()
            reports = [Report(*r) for r in res]
            return reports
        except Exception as e:
            print(e)

def has_appointment(self, client_id, prof_id):
    '''Check if client has appointment with professional'''
    qry = f'select 1 from salon_appointment where consumer_id = {client_id} and provider_id = {prof_id}'
    with self.__connection.cursor() as curr:
        try:
            curr.execute(qry)
            return curr.fetchone() is not None
        except Exception as e:
            print(e)

import pdb
db = Database()
if __name__ == '__main__':
    db.run_sql_script('./database.sql')
