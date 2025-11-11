from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem, QHeaderView
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class Nilai(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Memuat UI
        ui_file = QFile("nilai.ui")
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(ui_file, self)
        ui_file.close()

        self.setWindowTitle("Form Nilai")
        self.db = my_cruddb()

        # Menyambungkan tombol aksi dengan metode
        self.ui.btnSimpan.clicked.connect(self.simpan)
        self.ui.btnEdit.clicked.connect(self.edit)
        self.ui.btnHapus.clicked.connect(self.hapus)
        self.ui.btnRefresh.clicked.connect(self.refresh)

        # Menghitung rata-rata secara otomatis saat nilai berubah
        for spin in [self.ui.spinTugas, self.ui.spinUTS, self.ui.spinUAS]:
            spin.valueChanged.connect(self.hitung_rata)

        # Menghubungkan item tabel dengan form input
        self.ui.tableWidget.itemSelectionChanged.connect(self.isi_form)

        # Memuat data ComboBox dan menampilkan data awal
        self.load_data()
        self.tampil_data()
        self.ui.show()

        # Menghubungkan QLineEdit pencarian dengan metode pencarian
        self.ui.txtSearch.textChanged.connect(self.cari_data)

    def load_data(self):
        """Memuat data ComboBox untuk siswa dan mata pelajaran"""
        self.load_siswa()
        self.load_mapel()

    def load_siswa(self):
        """Memuat data siswa ke ComboBox"""
        data = self.db.ambil_data("SELECT id_siswa, nama_siswa FROM siswa")
        self.ui.cmbSiswa.clear()
        for row in data:
            self.ui.cmbSiswa.addItem(row[1], row[0])

    def load_mapel(self):
        """Memuat data mata pelajaran ke ComboBox"""
        data = self.db.ambil_data("SELECT id_mapel, nama_mapel FROM mata_pelajaran")
        self.ui.cmbMapel.clear()
        for row in data:
            self.ui.cmbMapel.addItem(row[1], row[0])

    def hitung_rata(self):
        """Menghitung rata-rata nilai dan menampilkan pada form"""
        rata = (self.ui.spinTugas.value() + self.ui.spinUTS.value() + self.ui.spinUAS.value()) / 3
        self.ui.txtRata.setText(f"{rata:.2f}")

    def simpan(self):
        """Menyimpan data nilai siswa ke database"""
        id_siswa = self.ui.cmbSiswa.currentData()
        id_mapel = self.ui.cmbMapel.currentData()
        nilai_tugas = self.ui.spinTugas.value()
        nilai_uts = self.ui.spinUTS.value()
        nilai_uas = self.ui.spinUAS.value()

        sql = """
            INSERT INTO nilai (id_siswa, id_mapel, nilai_tugas, nilai_uts, nilai_uas)
            VALUES (%s, %s, %s, %s, %s)
        """
        val = (id_siswa, id_mapel, nilai_tugas, nilai_uts, nilai_uas)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Nilai berhasil disimpan.")
            self.tampil_data()
            self.bersih()

    def edit(self):
        """Mengedit data nilai siswa yang sudah ada"""
        id_nilai = self.ui.txtID.text()
        if not id_nilai:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diubah!")
            return

        id_siswa = self.ui.cmbSiswa.currentData()
        id_mapel = self.ui.cmbMapel.currentData()
        nilai_tugas = self.ui.spinTugas.value()
        nilai_uts = self.ui.spinUTS.value()
        nilai_uas = self.ui.spinUAS.value()

        sql = """
            UPDATE nilai
            SET id_siswa=%s, id_mapel=%s, nilai_tugas=%s, nilai_uts=%s, nilai_uas=%s
            WHERE id_nilai=%s
        """
        val = (id_siswa, id_mapel, nilai_tugas, nilai_uts, nilai_uas, id_nilai)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Nilai berhasil diubah.")
            self.tampil_data()
            self.bersih()

    def hapus(self):
        """Menghapus data nilai siswa berdasarkan ID"""
        id_nilai = self.ui.txtID.text()
        if not id_nilai:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return

        sql = "DELETE FROM nilai WHERE id_nilai=%s"
        val = (id_nilai,)

        if self.db.eksekusi(sql, val):
            QMessageBox.information(self, "Berhasil", "Data nilai dihapus.")
            self.tampil_data()
            self.bersih()

    def refresh(self):
        """Menyegarkan form dan data tabel"""
        self.bersih()
        self.tampil_data()

    def bersih(self):
        """Membersihkan form input"""
        self.ui.txtID.clear()
        self.ui.cmbSiswa.setCurrentIndex(0)
        self.ui.cmbMapel.setCurrentIndex(0)
        self.ui.spinTugas.setValue(0)
        self.ui.spinUTS.setValue(0)
        self.ui.spinUAS.setValue(0)
        self.ui.txtRata.clear()

    def tampil_data(self):
        """Menampilkan data nilai siswa di tabel"""
        sql = """
            SELECT n.id_nilai, s.nama_siswa, m.nama_mapel,
                   n.nilai_tugas, n.nilai_uts, n.nilai_uas,
                   n.rata_rata
            FROM nilai n
            LEFT JOIN siswa s ON n.id_siswa = s.id_siswa
            LEFT JOIN mata_pelajaran m ON n.id_mapel = m.id_mapel
        """
        hasil = self.db.ambil_data(sql)

        table = self.ui.tableWidget
        table.setRowCount(0)
        table.setColumnCount(7)
        table.setHorizontalHeaderLabels([
            "ID", "Siswa", "Mata Pelajaran", "Tugas", "UTS", "UAS", "Rata-rata"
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
        self.ui.cmbSiswa.setCurrentText(t.item(row, 1).text())
        self.ui.cmbMapel.setCurrentText(t.item(row, 2).text())
        self.ui.spinTugas.setValue(float(t.item(row, 3).text()))
        self.ui.spinUTS.setValue(float(t.item(row, 4).text()))
        self.ui.spinUAS.setValue(float(t.item(row, 5).text()))
        self.ui.txtRata.setText(t.item(row, 6).text())

    def cari_data(self):
        """Mencari data berdasarkan input pencarian di txtSearch"""
        query = self.ui.txtSearch.text().strip()  # Menghapus spasi di awal dan akhir

        # Jika query kosong, tampilkan semua data
        if not query:
            self.tampil_data()
            return

        # Menentukan apakah query berupa angka atau string
        try:
            # Cek apakah query bisa dikonversi ke angka (untuk nilai Tugas, UTS, UAS, atau Rata-rata)
            query_float = float(query)
            # Jika bisa, buat pencarian berdasarkan nilai numerik
            sql = """
                SELECT n.id_nilai, s.nama_siswa, m.nama_mapel,
                       n.nilai_tugas, n.nilai_uts, n.nilai_uas,
                       n.rata_rata
                FROM nilai n
                LEFT JOIN siswa s ON n.id_siswa = s.id_siswa
                LEFT JOIN mata_pelajaran m ON n.id_mapel = m.id_mapel
                WHERE s.nama_siswa LIKE %s
                   OR m.nama_mapel LIKE %s
                   OR n.id_nilai LIKE %s
                   OR n.nilai_tugas = %s
                   OR n.nilai_uts = %s
                   OR n.nilai_uas = %s
                   OR n.rata_rata = %s
            """
            val = ('%' + query + '%', '%' + query + '%', '%' + query + '%', query_float, query_float, query_float, query_float)

        except ValueError:
            # Jika query bukan angka, lakukan pencarian berdasarkan teks (string)
            sql = """
                SELECT n.id_nilai, s.nama_siswa, m.nama_mapel,
                       n.nilai_tugas, n.nilai_uts, n.nilai_uas,
                       n.rata_rata
                FROM nilai n
                LEFT JOIN siswa s ON n.id_siswa = s.id_siswa
                LEFT JOIN mata_pelajaran m ON n.id_mapel = m.id_mapel
                WHERE s.nama_siswa LIKE %s
                   OR m.nama_mapel LIKE %s
                   OR n.id_nilai LIKE %s
                   OR n.nilai_tugas LIKE %s
                   OR n.nilai_uts LIKE %s
                   OR n.nilai_uas LIKE %s
                   OR n.rata_rata LIKE %s
            """
            val = ('%' + query + '%', '%' + query + '%', '%' + query + '%', '%' + query + '%', '%' + query + '%', '%' + query + '%', '%' + query + '%')

        # Eksekusi query pencarian
        hasil = self.db.ambil_data(sql, val)

        table = self.ui.tableWidget
        table.setRowCount(0)
        for r, row in enumerate(hasil):
            table.insertRow(r)
            for c, data in enumerate(row):
                table.setItem(r, c, QTableWidgetItem(str(data)))
