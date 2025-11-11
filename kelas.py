from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem, QHeaderView
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb


class Kelas(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = self.load_ui("kelas.ui")
        self.db = my_cruddb()

        # Set judul jendela dan isi combo box
        self.setWindowTitle("Form Data Kelas")
        self.isi_combo_ruang_wali_kelas()

        # Hubungkan tombol dengan fungsi terkait
        self.connect_buttons()

        # Tampilkan data awal
        self.tampil_data()

    def load_ui(self, ui_file: str):
        """Memuat file UI dan mengembalikan objek UI."""
        ui_file = QFile(ui_file)
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        ui = loader.load(ui_file, self)
        ui_file.close()
        return ui

    def connect_buttons(self):
        """Menghubungkan tombol UI dengan fungsi terkait."""
        self.ui.btnSimpan.clicked.connect(self.simpan_data)
        self.ui.btnEdit.clicked.connect(self.ubah_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)
        self.ui.btnRefresh.clicked.connect(self.bersihkan_form)
        self.ui.txtSearchKelas.textChanged.connect(self.cari_data)
        self.ui.tblKelas.itemSelectionChanged.connect(self.isi_form_dari_tabel)

    def isi_combo_ruang_wali_kelas(self):
        """Mengisi combo box untuk ruang dan wali kelas."""
        self.isi_combo(self.ui.cmbRuang, "SELECT id_ruang, nama_ruang FROM ruang")
        self.isi_combo(self.ui.cmbWaliKelas, "SELECT id_guru, nama_guru FROM guru")

    def isi_combo(self, combo, query):
        """Fungsi bantu untuk mengisi combo box."""
        combo.clear()
        hasil = self.db.ambil_data(query)
        for id_item, nama_item in hasil:
            combo.addItem(nama_item, id_item)

    def simpan_data(self):
        """Menyimpan data kelas baru."""
        if not self.validate_form():
            return

        nama_kelas = self.ui.txtNamaKelas.text().strip()
        id_ruang = self.ui.cmbRuang.currentData()
        wali_kelas = self.ui.cmbWaliKelas.currentData()

        sql = "INSERT INTO kelas (nama_kelas, id_ruang, wali_kelas) VALUES (%s, %s, %s)"
        if self.db.eksekusi(sql, (nama_kelas, id_ruang, wali_kelas)):
            QMessageBox.information(self, "Berhasil", "Data kelas disimpan.")
            self.tampil_data()
            self.bersihkan_form()

    def ubah_data(self):
        """Memperbarui data kelas yang dipilih."""
        id_kelas = self.ui.txtIDKelas.text().strip()
        if not id_kelas:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diubah!")
            return

        nama_kelas = self.ui.txtNamaKelas.text().strip()
        id_ruang = self.ui.cmbRuang.currentData()
        wali_kelas = self.ui.cmbWaliKelas.currentData()

        sql = "UPDATE kelas SET nama_kelas=%s, id_ruang=%s, wali_kelas=%s WHERE id_kelas=%s"
        if self.db.eksekusi(sql, (nama_kelas, id_ruang, wali_kelas, id_kelas)):
            QMessageBox.information(self, "Berhasil", "Data kelas diubah.")
            self.tampil_data()
            self.bersihkan_form()

    def hapus_data(self):
        """Menghapus data kelas yang dipilih."""
        id_kelas = self.ui.txtIDKelas.text().strip()
        if not id_kelas:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return

        if self.db.eksekusi("DELETE FROM kelas WHERE id_kelas=%s", (id_kelas,)):
            QMessageBox.information(self, "Berhasil", "Data kelas dihapus.")
            self.tampil_data()
            self.bersihkan_form()

    def bersihkan_form(self):
        """Membersihkan seluruh form input."""
        self.ui.txtIDKelas.clear()
        self.ui.txtNamaKelas.clear()
        self.ui.cmbRuang.setCurrentIndex(0)
        self.ui.cmbWaliKelas.setCurrentIndex(0)
        self.ui.tblKelas.clearSelection()

    def tampil_data(self, search_term: str = ""):
        """Menampilkan data berdasarkan kata kunci pencarian."""
        sql, params = self.generate_sql_query(search_term)
        hasil = self.db.ambil_data(sql, params)

        table = self.ui.tblKelas
        table.setRowCount(0)
        table.setColumnCount(4)
        table.setHorizontalHeaderLabels(["ID", "Nama Kelas", "Ruang", "Wali Kelas"])

        for row_num, row_data in enumerate(hasil):
            table.insertRow(row_num)
            for col_num, data in enumerate(row_data):
                table.setItem(row_num, col_num, QTableWidgetItem(str(data)))

        header = table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeToContents)
        header.setStretchLastSection(True)

    def generate_sql_query(self, search_term: str):
        """Membuat query SQL berdasarkan kata kunci pencarian."""
        if search_term:
            if search_term.isdigit():
                sql = """
                    SELECT k.id_kelas, k.nama_kelas, r.nama_ruang, g.nama_guru
                    FROM kelas k
                    LEFT JOIN ruang r ON k.id_ruang = r.id_ruang
                    LEFT JOIN guru g ON k.wali_kelas = g.id_guru
                    WHERE k.id_kelas = %s OR k.nama_kelas LIKE %s OR r.nama_ruang LIKE %s OR g.nama_guru LIKE %s
                """
                like = f"%{search_term}%"
                return sql, (int(search_term), like, like, like)
            else:
                sql = """
                    SELECT k.id_kelas, k.nama_kelas, r.nama_ruang, g.nama_guru
                    FROM kelas k
                    LEFT JOIN ruang r ON k.id_ruang = r.id_ruang
                    LEFT JOIN guru g ON k.wali_kelas = g.id_guru
                    WHERE k.nama_kelas LIKE %s OR r.nama_ruang LIKE %s OR g.nama_guru LIKE %s
                """
                like = f"%{search_term}%"
                return sql, (like, like, like)
        else:
            sql = """
                SELECT k.id_kelas, k.nama_kelas, r.nama_ruang, g.nama_guru
                FROM kelas k
                LEFT JOIN ruang r ON k.id_ruang = r.id_ruang
                LEFT JOIN guru g ON k.wali_kelas = g.id_guru
            """
            return sql, ()

    def cari_data(self):
        """Mencari data berdasarkan input pencarian."""
        term = self.ui.txtSearchKelas.text().strip()
        self.tampil_data(term)

    def isi_form_dari_tabel(self):
        """Mengisi form berdasarkan data yang dipilih dari tabel."""
        table = self.ui.tblKelas
        selected = table.currentRow()
        if selected >= 0:
            self.ui.txtIDKelas.setText(table.item(selected, 0).text())
            self.ui.txtNamaKelas.setText(table.item(selected, 1).text())

            nama_ruang = table.item(selected, 2).text()
            nama_guru = table.item(selected, 3).text()

            idx_ruang = self.ui.cmbRuang.findText(nama_ruang)
            idx_guru = self.ui.cmbWaliKelas.findText(nama_guru)
            if idx_ruang >= 0:
                self.ui.cmbRuang.setCurrentIndex(idx_ruang)
            if idx_guru >= 0:
                self.ui.cmbWaliKelas.setCurrentIndex(idx_guru)

    def validate_form(self):
        """Memvalidasi form sebelum menyimpan atau memperbarui data."""
        if not self.ui.txtNamaKelas.text().strip():
            QMessageBox.warning(self, "Peringatan", "Nama kelas harus diisi!")
            return False
        return True
