from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem, QHeaderView
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class JadwalPelajaran(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Memuat file UI
        ui_file = QFile("jadwal_pelajaran.ui")
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(ui_file, self)
        ui_file.close()

        self.setWindowTitle("Form Jadwal Pelajaran")
        self.db = my_cruddb()

        # Menghubungkan tombol aksi dengan metode
        self.ui.btnSimpan.clicked.connect(self.simpan)
        self.ui.btnEdit.clicked.connect(self.edit)
        self.ui.btnHapus.clicked.connect(self.hapus)
        self.ui.btnRefresh.clicked.connect(self.bersih)

        # Menghubungkan tabel dengan form input
        self.ui.tableWidget.itemSelectionChanged.connect(self.isi_form)

        # Menambahkan pencarian berdasarkan QLineEdit
        self.ui.txtSearch.textChanged.connect(self.cari_data)  # Menghubungkan fungsi pencarian

        # Memuat data comboBox dan menampilkan data awal
        self.load_data()
        self.tampil_data()
        self.ui.show()

    def load_data(self):
        """Memuat data untuk comboBox"""
        self.load_kelas()
        self.load_mapel()
        self.load_guru()
        self.load_hari()

    def load_kelas(self):
        """Memuat data kelas ke ComboBox"""
        data = self.db.ambil_data("SELECT id_kelas, nama_kelas FROM kelas")
        self.ui.cmbKelas.clear()
        for row in data:
            self.ui.cmbKelas.addItem(row[1], row[0])

    def load_mapel(self):
        """Memuat data mata pelajaran ke ComboBox"""
        data = self.db.ambil_data("SELECT id_mapel, nama_mapel FROM mata_pelajaran")
        self.ui.cmbMapel.clear()
        for row in data:
            self.ui.cmbMapel.addItem(row[1], row[0])

    def load_guru(self):
        """Memuat data guru ke ComboBox"""
        data = self.db.ambil_data("SELECT id_guru, nama_guru FROM guru")
        self.ui.cmbGuru.clear()
        for row in data:
            self.ui.cmbGuru.addItem(row[1], row[0])

    def load_hari(self):
        """Memuat pilihan hari ke ComboBox"""
        self.ui.cmbHari.clear()
        self.ui.cmbHari.addItems(["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu"])

    def simpan(self):
        """Menyimpan data jadwal pelajaran ke database"""
        id_kelas = self.ui.cmbKelas.currentData()
        id_mapel = self.ui.cmbMapel.currentData()
        id_guru = self.ui.cmbGuru.currentData()
        hari = self.ui.cmbHari.currentText()
        jam_mulai = self.ui.timeMulai.time().toString("HH:mm:ss")
        jam_selesai = self.ui.timeSelesai.time().toString("HH:mm:ss")

        sql = """
            INSERT INTO jadwal_pelajaran (id_kelas, id_mapel, id_guru, hari, jam_mulai, jam_selesai)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        val = (id_kelas, id_mapel, id_guru, hari, jam_mulai, jam_selesai)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Jadwal berhasil ditambahkan.")
            self.tampil_data()
            self.bersih()

    def edit(self):
        """Mengedit data jadwal pelajaran yang sudah ada"""
        id_jadwal = self.ui.txtID.text()
        if not id_jadwal:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diubah!")
            return

        id_kelas = self.ui.cmbKelas.currentData()
        id_mapel = self.ui.cmbMapel.currentData()
        id_guru = self.ui.cmbGuru.currentData()
        hari = self.ui.cmbHari.currentText()
        jam_mulai = self.ui.timeMulai.time().toString("HH:mm:ss")
        jam_selesai = self.ui.timeSelesai.time().toString("HH:mm:ss")

        sql = """
            UPDATE jadwal_pelajaran
            SET id_kelas=%s, id_mapel=%s, id_guru=%s, hari=%s,
                jam_mulai=%s, jam_selesai=%s
            WHERE id_jadwal=%s
        """
        val = (id_kelas, id_mapel, id_guru, hari, jam_mulai, jam_selesai, id_jadwal)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Data jadwal berhasil diubah.")
            self.tampil_data()
            self.bersih()

    def hapus(self):
        """Menghapus data jadwal pelajaran berdasarkan ID"""
        id_jadwal = self.ui.txtID.text()
        if not id_jadwal:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return

        sql = "DELETE FROM jadwal_pelajaran WHERE id_jadwal=%s"
        val = (id_jadwal,)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Data jadwal berhasil dihapus.")
            self.tampil_data()
            self.bersih()

    def bersih(self):
        """Membersihkan form input"""
        self.ui.txtID.clear()
        self.ui.cmbKelas.setCurrentIndex(0)
        self.ui.cmbMapel.setCurrentIndex(0)
        self.ui.cmbGuru.setCurrentIndex(0)
        self.ui.cmbHari.setCurrentIndex(0)
        self.ui.timeMulai.setTime(self.ui.timeMulai.minimumTime())
        self.ui.timeSelesai.setTime(self.ui.timeSelesai.minimumTime())

    def tampil_data(self):
        """Menampilkan data jadwal pelajaran di tabel"""
        sql = """
            SELECT j.id_jadwal, k.nama_kelas, m.nama_mapel, g.nama_guru,
                   j.hari, j.jam_mulai, j.jam_selesai
            FROM jadwal_pelajaran j
            LEFT JOIN kelas k ON j.id_kelas = k.id_kelas
            LEFT JOIN mata_pelajaran m ON j.id_mapel = m.id_mapel
            LEFT JOIN guru g ON j.id_guru = g.id_guru
        """
        hasil = self.db.ambil_data(sql)

        table = self.ui.tableWidget
        table.setRowCount(0)
        table.setColumnCount(7)
        table.setHorizontalHeaderLabels(
            ["ID", "Kelas", "Mapel", "Guru", "Hari", "Jam Mulai", "Jam Selesai"]
        )

        for r, row in enumerate(hasil):
            table.insertRow(r)
            for c, data in enumerate(row):
                table.setItem(r, c, QTableWidgetItem(str(data)))

        header = table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeToContents)
        header.setStretchLastSection(True)

    def isi_form(self):
        """Mengisi form berdasarkan data yang dipilih dari tabel"""
        t = self.ui.tableWidget
        row = t.currentRow()
        if row < 0:
            return

        self.ui.txtID.setText(t.item(row, 0).text())
        self.ui.cmbKelas.setCurrentText(t.item(row, 1).text())
        self.ui.cmbMapel.setCurrentText(t.item(row, 2).text())
        self.ui.cmbGuru.setCurrentText(t.item(row, 3).text())
        self.ui.cmbHari.setCurrentText(t.item(row, 4).text())
        self.ui.timeMulai.setTimeFromText(t.item(row, 5).text())
        self.ui.timeSelesai.setTimeFromText(t.item(row, 6).text())

    def cari_data(self):
        """Fungsi untuk pencarian data berdasarkan input di QLineEdit"""
        search_text = self.ui.txtSearch.text()  # Mengambil teks pencarian

        sql = """
            SELECT j.id_jadwal, k.nama_kelas, m.nama_mapel, g.nama_guru,
                   j.hari, j.jam_mulai, j.jam_selesai
            FROM jadwal_pelajaran j
            LEFT JOIN kelas k ON j.id_kelas = k.id_kelas
            LEFT JOIN mata_pelajaran m ON j.id_mapel = m.id_mapel
            LEFT JOIN guru g ON j.id_guru = g.id_guru
            WHERE j.id_jadwal LIKE %s OR k.nama_kelas LIKE %s OR m.nama_mapel LIKE %s OR g.nama_guru LIKE %s OR j.hari LIKE %s
                  OR j.jam_mulai LIKE %s OR j.jam_selesai LIKE %s
        """
        # Query pencarian berdasarkan ID jadwal, nama kelas, mata pelajaran, nama guru, hari, jam mulai, dan jam selesai
        val = ('%' + search_text + '%',) * 7  # Menambahkan wildcard '%' untuk pencarian partial

        hasil = self.db.ambil_data(sql, val)

        # Menampilkan hasil pencarian pada tabel
        self.tampilkan_hasil(hasil)

    def tampilkan_hasil(self, hasil):
        """Menampilkan hasil pencarian pada tabel"""
        table = self.ui.tableWidget
        table.setRowCount(0)
        table.setColumnCount(7)
        table.setHorizontalHeaderLabels(
            ["ID", "Kelas", "Mapel", "Guru", "Hari", "Jam Mulai", "Jam Selesai"]
        )

        for r, row in enumerate(hasil):
            table.insertRow(r)
            for c, data in enumerate(row):
                table.setItem(r, c, QTableWidgetItem(str(data)))

        header = table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeToContents)
        header.setStretchLastSection(True)
