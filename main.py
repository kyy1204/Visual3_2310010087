# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from guru import Guru
from kelas import Kelas
from jadwal_pelajaran import JadwalPelajaran
from mata_pelajaran import MataPelajaran
from ruang import Ruang
from nilai import Nilai
from siswa import Siswa


class HalamanUtama:
    def __init__(self):
        # Muat file main.ui
        ui_file = QFile("main.ui")
        ui_file.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.window = loader.load(ui_file)
        ui_file.close()

        # Hubungkan klik ke menuutama
        self.window.actionGuru.triggered.connect(self.buka_guru)
        self.window.actionKelas.triggered.connect(self.buka_kelas)
        self.window.actionJadwal_pelajaran.triggered.connect(self.buka_jadwalpelajaran)
        self.window.actionMata_pelajaran.triggered.connect(self.buka_matapelajaran)
        self.window.actionRuang.triggered.connect(self.buka_ruang)
        self.window.actionNilai.triggered.connect(self.buka_nilai)
        self.window.actionSiswa.triggered.connect(self.buka_siswa)


    def buka_guru(self):
        self.form_guru = Guru()
        self.form_guru.show()

    def buka_kelas(self):
        self.form_kelas = Kelas()
        self.form_kelas.show()

    def buka_jadwalpelajaran(self):
        self.form_jadwalpelajaran = JadwalPelajaran()
        self.form_jadwalpelajaran.show()

    def buka_matapelajaran(self):
        self.form_matapelajaran = MataPelajaran()
        self.form_matapelajaran.show()

    def buka_ruang(self):
        self.form_ruang = Ruang()
        self.form_ruang.show()

    def buka_nilai(self):
        self.form_nilai = Nilai()
        self.form_nilai.show()

    def buka_siswa(self):
        self.form_siswa = Siswa()
        self.form_siswa.show()

    def show(self):
        self.window.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    main = HalamanUtama()
    main.show()
    sys.exit(app.exec())
