from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem, QHeaderView
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb


class Ruang(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # === Memuat UI ===
        self.ui = self.load_ui("ruang.ui")
        self.db = my_cruddb()

        # === Menghubungkan Tombol dengan Fungsi ===
        self.connect_buttons()

        # === Menampilkan Data Awal ===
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
        self.ui.txtSearchRuang.textChanged.connect(self.cari_data)
        self.ui.tableWidget.itemSelectionChanged.connect(self.isi_form_dari_tabel)

    def simpan_data(self):
        """Menyimpan data ruang baru."""
        nama_ruang = self.ui.txtNamaRuang.text().strip()
        kapasitas = self.ui.spnKapasitas.value()

        if not nama_ruang:
            QMessageBox.warning(self, "Peringatan", "Nama ruang harus diisi!")
            return

        sql = "INSERT INTO ruang (nama_ruang, kapasitas) VALUES (%s, %s)"
        val = (nama_ruang, kapasitas)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Data ruang disimpan.")
            self.tampil_data()
            self.bersihkan_form()

    def ubah_data(self):
        """Memperbarui data ruang yang dipilih."""
        id_ruang = self.ui.txtIDRuang.text().strip()
        if not id_ruang:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diubah!")
            return

        nama_ruang = self.ui.txtNamaRuang.text().strip()
        kapasitas = self.ui.spnKapasitas.value()

        sql = "UPDATE ruang SET nama_ruang=%s, kapasitas=%s WHERE id_ruang=%s"
        val = (nama_ruang, kapasitas, id_ruang)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Data ruang diubah.")
            self.tampil_data()
            self.bersihkan_form()

    def hapus_data(self):
        """Menghapus data ruang yang dipilih."""
        id_ruang = self.ui.txtIDRuang.text().strip()
        if not id_ruang:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return

        sql = "DELETE FROM ruang WHERE id_ruang=%s"
        val = (id_ruang,)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Data ruang dihapus.")
            self.tampil_data()
            self.bersihkan_form()

    def bersihkan_form(self):
        """Membersihkan semua field pada form."""
        self.ui.txtIDRuang.clear()
        self.ui.txtNamaRuang.clear()
        self.ui.spnKapasitas.setValue(0)
        self.ui.tableWidget.clearSelection()

    def tampil_data(self, search_term=""):
        """Menampilkan data berdasarkan kata kunci pencarian."""
        sql, params = self.generate_sql_query(search_term)
        hasil = self.db.ambil_data(sql, params)

        table = self.ui.tableWidget
        table.setRowCount(0)
        table.setColumnCount(3)
        table.setHorizontalHeaderLabels(["ID Ruang", "Nama Ruang", "Kapasitas"])

        for row_num, row_data in enumerate(hasil):
            table.insertRow(row_num)
            for col_num, data in enumerate(row_data):
                table.setItem(row_num, col_num, QTableWidgetItem(str(data)))

        header = table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeToContents)
        header.setStretchLastSection(True)

    def generate_sql_query(self, search_term: str):
        """Membuat query SQL berdasarkan kata kunci pencarian."""
        if search_term.isdigit():
            sql = "SELECT id_ruang, nama_ruang, kapasitas FROM ruang WHERE id_ruang = %s OR kapasitas = %s"
            val = (int(search_term), int(search_term))
        else:
            sql = "SELECT id_ruang, nama_ruang, kapasitas FROM ruang WHERE nama_ruang LIKE %s"
            val = ('%' + search_term + '%',)
        return sql, val

    def cari_data(self):
        """Mencari data berdasarkan input pencarian."""
        search_term = self.ui.txtSearchRuang.text().strip()
        self.tampil_data(search_term)

    def isi_form_dari_tabel(self):
        """Mengisi form berdasarkan baris yang dipilih dari tabel."""
        table = self.ui.tableWidget
        selected = table.currentRow()
        if selected >= 0:
            self.ui.txtIDRuang.setText(table.item(selected, 0).text())
            self.ui.txtNamaRuang.setText(table.item(selected, 1).text())
            self.ui.spnKapasitas.setValue(int(table.item(selected, 2).text()))
