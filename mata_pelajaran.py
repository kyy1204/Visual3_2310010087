from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem, QHeaderView
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class MataPelajaran(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Memuat file UI
        ui_file = QFile("mata_pelajaran.ui")
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(ui_file, self)
        ui_file.close()

        self.setWindowTitle("Form Data Mata Pelajaran")
        self.db = my_cruddb()

        # Mengisi ComboBox dengan daftar guru
        self.isi_combo_guru()

        # Menghubungkan tombol aksi dengan metode terkait
        self.ui.btnSimpan.clicked.connect(self.simpan_data)
        self.ui.btnEdit.clicked.connect(self.ubah_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)
        self.ui.btnRefresh.clicked.connect(self.bersihkan_form)

        # Menghubungkan perubahan teks pencarian dengan fungsi pencarian
        self.ui.txtSearch.textChanged.connect(self.cari_data)

        # Menampilkan data awal
        self.tampil_data()

        # Menghubungkan perubahan pilihan tabel dengan form
        self.ui.tblMapel.itemSelectionChanged.connect(self.isi_form_dari_tabel)

    def isi_combo_guru(self):
        """Mengisi ComboBox dengan daftar guru"""
        self.ui.cmbGuru.clear()
        hasil = self.db.ambil_data("SELECT id_guru, nama_guru FROM guru")
        for row in hasil:
            self.ui.cmbGuru.addItem(row[1], row[0])

    def simpan_data(self):
        """Menyimpan data mata pelajaran"""
        nama_mapel = self.ui.txtNamaMapel.text()
        id_guru = self.ui.cmbGuru.currentData()

        if not nama_mapel:
            QMessageBox.warning(self, "Peringatan", "Nama mata pelajaran harus diisi!")
            return

        sql = "INSERT INTO mata_pelajaran (nama_mapel, id_guru) VALUES (%s, %s)"
        val = (nama_mapel, id_guru)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Data mata pelajaran disimpan.")
            self.tampil_data()
            self.bersihkan_form()

    def ubah_data(self):
        """Mengubah data mata pelajaran"""
        id_mapel = self.ui.txtIDMapel.text()
        if not id_mapel:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diubah!")
            return

        nama_mapel = self.ui.txtNamaMapel.text()
        id_guru = self.ui.cmbGuru.currentData()

        sql = "UPDATE mata_pelajaran SET nama_mapel=%s, id_guru=%s WHERE id_mapel=%s"
        val = (nama_mapel, id_guru, id_mapel)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Data mata pelajaran diubah.")
            self.tampil_data()
            self.bersihkan_form()

    def hapus_data(self):
        """Menghapus data mata pelajaran"""
        id_mapel = self.ui.txtIDMapel.text()
        if not id_mapel:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return

        sql = "DELETE FROM mata_pelajaran WHERE id_mapel=%s"
        val = (id_mapel,)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Data mata pelajaran dihapus.")
            self.tampil_data()
            self.bersihkan_form()

    def bersihkan_form(self):
        """Membersihkan form input"""
        self.ui.txtIDMapel.clear()
        self.ui.txtNamaMapel.clear()
        self.ui.cmbGuru.setCurrentIndex(0)
        self.ui.tblMapel.clearSelection()

    def tampil_data(self, search_term: str = ""):
        """Menampilkan data mata pelajaran di tabel berdasarkan kata kunci pencarian"""
        sql = """
        SELECT m.id_mapel, m.nama_mapel, g.nama_guru
        FROM mata_pelajaran m
        LEFT JOIN guru g ON m.id_guru = g.id_guru
        WHERE m.id_mapel LIKE %s OR m.nama_mapel LIKE %s OR g.nama_guru LIKE %s
        """
        like = f"%{search_term}%"  # Menambahkan wildcard untuk pencarian yang lebih fleksibel
        hasil = self.db.ambil_data(sql, (like, like, like))

        table = self.ui.tblMapel
        table.setRowCount(0)
        table.setColumnCount(3)
        table.setHorizontalHeaderLabels(["ID", "Nama Mata Pelajaran", "Guru Pengajar"])

        for row_num, row_data in enumerate(hasil):
            table.insertRow(row_num)
            for col_num, data in enumerate(row_data):
                table.setItem(row_num, col_num, QTableWidgetItem(str(data)))

        header = table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeToContents)
        header.setStretchLastSection(True)

    def cari_data(self):
        """Mencari data berdasarkan input pencarian"""
        search_term = self.ui.txtSearch.text().strip()  # Mendapatkan teks dari QLineEdit
        self.tampil_data(search_term)  # Menampilkan data berdasarkan kata kunci pencarian

    def isi_form_dari_tabel(self):
        """Mengisi form dengan data yang dipilih dari tabel"""
        table = self.ui.tblMapel
        selected = table.currentRow()
        if selected >= 0:
            self.ui.txtIDMapel.setText(table.item(selected, 0).text())
            self.ui.txtNamaMapel.setText(table.item(selected, 1).text())

            nama_guru = table.item(selected, 2).text()
            idx_guru = self.ui.cmbGuru.findText(nama_guru)
            if idx_guru >= 0:
                self.ui.cmbGuru.setCurrentIndex(idx_guru)
