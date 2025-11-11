# crudDB.py
import mysql.connector
from mysql.connector import Error


class my_cruddb:
    def __init__(self):
        try:
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="tugasvisual3_2310010087"
            )
            self.cursor = self.conn.cursor()
            print(" Koneksi ke database berhasil.")
        except Error as e:
            print(f" Gagal konek ke database: {e}")

    def eksekusi(self, query, data=None):
        try:
            self.cursor.execute(query, data)
            self.conn.commit()
            return True
        except Error as e:
            print(f" Query error: {e}")
            return False

    def ambil_data(self, query, data=None):
        self.cursor.execute(query, data)
        return self.cursor.fetchall()
