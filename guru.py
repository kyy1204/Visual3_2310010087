from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem, QHeaderView
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb


class Guru(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        # === Load File UI ===
        ui_file = QFile("guru.ui")
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(ui_file, self)
        ui_file.close()
        self.setWindowTitle("Form Data Guru")

        # === Koneksi ke Database ===
        self.db = my_cruddb()

        # === Hubungkan Tombol ===
        self.ui.btnSimpan.clicked.connect(self.simpan_data)
        self.ui.btnEdit.clicked.connect(self.ubah_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)
        self.ui.btnBersih.clicked.connect(self.bersihkan_form)

        self.ui.txtSearch.textChanged.connect(self.cari_data)

        # === Tampilkan Data Awal ===
        self.tampil_data()
        self.ui.tableWidget.itemSelectionChanged.connect(self.isi_form_dari_tabel)
        self.ui.show()

    def simpan_data(self):
        id_guru = self.ui.txtID.text()
        nip = self.ui.txtNIP.text()
        nama = self.ui.txtNama.text()
        kelamin = self.ui.cmbKelamin.currentText()
        alamat = self.ui.txtAlamat.toPlainText()
        telp = self.ui.txtTelp.text()

        if not self.validasi_input(id_guru, nip, nama):
            return

        sql = "INSERT INTO guru (id_guru, nip, nama_guru, jenis_kelamin, alamat, no_telp) VALUES (%s, %s, %s, %s, %s, %s)"
        val = (id_guru, nip, nama, kelamin, alamat, telp)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Data guru disimpan.")
            self.tampil_data()
            self.bersihkan_form()

    def ubah_data(self):
        id_guru = self.ui.txtID.text()
        if not id_guru:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diubah!")
            return

        nip = self.ui.txtNIP.text()
        nama = self.ui.txtNama.text()
        kelamin = self.ui.cmbKelamin.currentText()
        alamat = self.ui.txtAlamat.toPlainText()
        telp = self.ui.txtTelp.text()

        sql = "UPDATE guru SET nip=%s, nama_guru=%s, jenis_kelamin=%s, alamat=%s, no_telp=%s WHERE id_guru=%s"
        val = (nip, nama, kelamin, alamat, telp, id_guru)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Data guru diubah.")
            self.tampil_data()
            self.bersihkan_form()

    def hapus_data(self):
        id_guru = self.ui.txtID.text()
        if not id_guru:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return

        sql = "DELETE FROM guru WHERE id_guru=%s"
        val = (id_guru,)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Data guru dihapus.")
            self.tampil_data()
            self.bersihkan_form()

    def bersihkan_form(self):
        self.ui.txtID.clear()
        self.ui.txtNIP.clear()
        self.ui.txtNama.clear()
        self.ui.cmbKelamin.setCurrentIndex(0)
        self.ui.txtAlamat.clear()
        self.ui.txtTelp.clear()

    def tampil_data(self, search_term=""):
        if search_term.isdigit():
            sql = """SELECT id_guru, nip, nama_guru, jenis_kelamin, alamat, no_telp
                     FROM guru
                     WHERE id_guru = %s OR nip = %s OR no_telp = %s"""
            val = (search_term, search_term, search_term)
        else:
            sql = """SELECT id_guru, nip, nama_guru, jenis_kelamin, alamat, no_telp
                     FROM guru
                     WHERE nama_guru LIKE %s OR jenis_kelamin LIKE %s OR alamat LIKE %s"""
            val = ('%' + search_term + '%',) * 3

        hasil = self.db.ambil_data(sql, val)

        table = self.ui.tableWidget
        table.setRowCount(0)
        table.setColumnCount(6)
        table.setHorizontalHeaderLabels(["ID", "NIP", "Nama", "Jenis Kelamin", "Alamat", "No. Telepon"])

        for row_num, row_data in enumerate(hasil):
            table.insertRow(row_num)
            for col_num, data in enumerate(row_data):
                table.setItem(row_num, col_num, QTableWidgetItem(str(data)))

        header = table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeToContents)
        header.setStretchLastSection(True)

    def cari_data(self):
        search_term = self.ui.txtSearch.text().strip()
        self.tampil_data(search_term)

    def isi_form_dari_tabel(self):
        table = self.ui.tableWidget
        selected = table.currentRow()
        if selected >= 0:
            self.ui.txtID.setText(table.item(selected, 0).text())
            self.ui.txtNIP.setText(table.item(selected, 1).text())
            self.ui.txtNama.setText(table.item(selected, 2).text())

            jenis_kelamin = table.item(selected, 3).text().strip().capitalize()
            if jenis_kelamin.lower() == "laki-laki":
                self.ui.cmbKelamin.setCurrentText("Laki-laki")
            elif jenis_kelamin.lower() == "perempuan":
                self.ui.cmbKelamin.setCurrentText("Perempuan")
            else:
                self.ui.cmbKelamin.setCurrentIndex(0)

            self.ui.txtAlamat.setPlainText(table.item(selected, 4).text())
            self.ui.txtTelp.setText(table.item(selected, 5).text())

    def validasi_input(self, id_guru, nip, nama):
        if not nip or not nama:
            QMessageBox.warning(self, "Peringatan", "NIP dan Nama harus diisi!")
            return False
        if not id_guru:
            QMessageBox.warning(self, "Peringatan", "ID Guru harus diisi!")
            return False
        return True
