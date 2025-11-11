from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem, QHeaderView
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class Siswa(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Memuat file UI
        ui_file = QFile("siswa.ui")
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(ui_file, self)
        ui_file.close()

        self.setWindowTitle("Form Data Siswa")
        self.db = my_cruddb()

        # Menghubungkan tombol dengan metode
        self.ui.btnSimpan.clicked.connect(self.simpan)
        self.ui.btnEdit.clicked.connect(self.edit)
        self.ui.btnHapus.clicked.connect(self.hapus)
        self.ui.btnRefresh.clicked.connect(self.refresh)

        # Menghubungkan tabel dengan form input
        self.ui.tableWidget.itemSelectionChanged.connect(self.isi_form)

        # Menambahkan pencarian menggunakan QLineEdit
        self.ui.txtSearch.textChanged.connect(self.cari_data)  # Menambahkan pencarian otomatis saat teks berubah

        # Memuat ComboBox dan data awal
        self.load_kelas()
        self.load_kelamin()
        self.tampil_data()  # Panggilan tanpa parameter untuk pertama kali
        self.ui.show()

    def load_kelas(self):
        """Memuat data kelas ke ComboBox"""
        data = self.db.ambil_data("SELECT id_kelas, nama_kelas FROM kelas")
        self.ui.cmbKelas.clear()
        for row in data:
            self.ui.cmbKelas.addItem(row[1], row[0])

    def load_kelamin(self):
        """Memuat pilihan jenis kelamin ke ComboBox"""
        self.ui.cmbKelamin.clear()
        self.ui.cmbKelamin.addItems(["Laki-laki", "Perempuan"])

    def simpan(self):
        """Menyimpan data siswa ke database"""
        nis = self.ui.txtNIS.text()
        nama = self.ui.txtNama.text()
        kelamin = self.ui.cmbKelamin.currentText()
        alamat = self.ui.txtAlamat.toPlainText()
        tgl_lahir = self.ui.dateLahir.date().toString("yyyy-MM-dd")
        id_kelas = self.ui.cmbKelas.currentData()

        if not nis or not nama:
            QMessageBox.warning(self, "Peringatan", "NIS dan Nama harus diisi!")
            return

        sql = """
            INSERT INTO siswa (nis, nama_siswa, jenis_kelamin, alamat, tanggal_lahir, id_kelas)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        val = (nis, nama, kelamin, alamat, tgl_lahir, id_kelas)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Data siswa disimpan.")
            self.tampil_data()  # Tampil data setelah simpan
            self.bersih()

    def edit(self):
        """Mengedit data siswa yang sudah ada"""
        id_siswa = self.ui.txtID.text()
        if not id_siswa:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diubah!")
            return

        nis = self.ui.txtNIS.text()
        nama = self.ui.txtNama.text()
        kelamin = self.ui.cmbKelamin.currentText()
        alamat = self.ui.txtAlamat.toPlainText()
        tgl_lahir = self.ui.dateLahir.date().toString("yyyy-MM-dd")
        id_kelas = self.ui.cmbKelas.currentData()

        sql = """
            UPDATE siswa SET nis=%s, nama_siswa=%s, jenis_kelamin=%s,
            alamat=%s, tanggal_lahir=%s, id_kelas=%s
            WHERE id_siswa=%s
        """
        val = (nis, nama, kelamin, alamat, tgl_lahir, id_kelas, id_siswa)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Data siswa diubah.")
            self.tampil_data()  # Tampil data setelah edit
            self.bersih()

    def hapus(self):
        """Menghapus data siswa berdasarkan ID"""
        id_siswa = self.ui.txtID.text()
        if not id_siswa:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return

        sql = "DELETE FROM siswa WHERE id_siswa=%s"
        val = (id_siswa,)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Data siswa dihapus.")
            self.tampil_data()  # Tampil data setelah hapus
            self.bersih()

    def refresh(self):
        """Menyegarkan form dan data tabel"""
        self.bersih()
        self.tampil_data()

    def bersih(self):
        """Membersihkan form input"""
        self.ui.txtID.clear()
        self.ui.txtNIS.clear()
        self.ui.txtNama.clear()
        self.ui.cmbKelamin.setCurrentIndex(0)
        self.ui.txtAlamat.clear()
        self.ui.dateLahir.setDate(self.ui.dateLahir.minimumDate())
        self.ui.cmbKelas.setCurrentIndex(0)

    def tampil_data(self, search_term: str = ""):
        """Menampilkan data siswa di tabel berdasarkan pencarian"""
        sql, params = self.generate_sql_query(search_term)
        hasil = self.db.ambil_data(sql, params)

        table = self.ui.tableWidget
        table.setRowCount(0)
        table.setColumnCount(7)

        table.setHorizontalHeaderLabels([
            "ID", "NIS", "Nama Siswa", "Jenis Kelamin",
            "Alamat", "Tanggal Lahir", "Kelas"
        ])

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
        self.ui.txtNIS.setText(t.item(row, 1).text())
        self.ui.txtNama.setText(t.item(row, 2).text())
        self.ui.cmbKelamin.setCurrentText(t.item(row, 3).text())
        self.ui.txtAlamat.setPlainText(t.item(row, 4).text())
        self.ui.dateLahir.setDate(
            self.ui.dateLahir.date().fromString(t.item(row, 5).text(), "yyyy-MM-dd")
        )
        self.ui.cmbKelas.setCurrentText(t.item(row, 6).text())

    def cari_data(self):
        """Mencari data berdasarkan input pencarian"""
        term = self.ui.txtSearch.text().strip()  # Ambil teks dari QLineEdit
        self.tampil_data(term)

    def generate_sql_query(self, search_term: str):
        """Membuat query SQL berdasarkan kata kunci pencarian"""
        if search_term:
            like = f"%{search_term}%"
            sql = """
                SELECT s.id_siswa, s.nis, s.nama_siswa, s.jenis_kelamin,
                       s.alamat, s.tanggal_lahir, k.nama_kelas
                FROM siswa s
                LEFT JOIN kelas k ON s.id_kelas = k.id_kelas
                WHERE s.id_siswa LIKE %s OR s.nis LIKE %s OR s.nama_siswa LIKE %s
                OR s.jenis_kelamin LIKE %s OR s.alamat LIKE %s OR s.tanggal_lahir LIKE %s
                OR k.nama_kelas LIKE %s
            """
            return sql, (like, like, like, like, like, like, like)
        else:
            sql = """
                SELECT s.id_siswa, s.nis, s.nama_siswa, s.jenis_kelamin,
                       s.alamat, s.tanggal_lahir, k.nama_kelas
                FROM siswa s
                LEFT JOIN kelas k ON s.id_kelas = k.id_kelas
            """
            return sql, ()
