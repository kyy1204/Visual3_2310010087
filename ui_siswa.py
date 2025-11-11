# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'siswa.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QFrame,
    QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QTableWidget, QTableWidgetItem, QTextEdit,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(462, 379)
        self.frame = QFrame(Form)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(20, 10, 421, 361))
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.txtID = QLineEdit(self.frame)
        self.txtID.setObjectName(u"txtID")
        self.txtID.setGeometry(QRect(90, 0, 161, 20))
        self.lblID = QLabel(self.frame)
        self.lblID.setObjectName(u"lblID")
        self.lblID.setGeometry(QRect(20, 0, 51, 16))
        self.lblNIS = QLabel(self.frame)
        self.lblNIS.setObjectName(u"lblNIS")
        self.lblNIS.setGeometry(QRect(10, 30, 51, 20))
        self.txtNIS = QLineEdit(self.frame)
        self.txtNIS.setObjectName(u"txtNIS")
        self.txtNIS.setGeometry(QRect(90, 30, 161, 20))
        self.lblnama = QLabel(self.frame)
        self.lblnama.setObjectName(u"lblnama")
        self.lblnama.setGeometry(QRect(10, 60, 71, 16))
        self.txtNama = QLineEdit(self.frame)
        self.txtNama.setObjectName(u"txtNama")
        self.txtNama.setGeometry(QRect(90, 60, 161, 20))
        self.lblkelamin = QLabel(self.frame)
        self.lblkelamin.setObjectName(u"lblkelamin")
        self.lblkelamin.setGeometry(QRect(10, 90, 71, 16))
        self.cmbKelamin = QComboBox(self.frame)
        self.cmbKelamin.setObjectName(u"cmbKelamin")
        self.cmbKelamin.setGeometry(QRect(90, 90, 161, 22))
        self.lblalamat = QLabel(self.frame)
        self.lblalamat.setObjectName(u"lblalamat")
        self.lblalamat.setGeometry(QRect(20, 120, 41, 16))
        self.txtAlamat = QTextEdit(self.frame)
        self.txtAlamat.setObjectName(u"txtAlamat")
        self.txtAlamat.setGeometry(QRect(90, 120, 161, 21))
        self.lbltgl = QLabel(self.frame)
        self.lbltgl.setObjectName(u"lbltgl")
        self.lbltgl.setGeometry(QRect(0, 150, 91, 16))
        self.lbltgl.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.dateLahir = QDateEdit(self.frame)
        self.dateLahir.setObjectName(u"dateLahir")
        self.dateLahir.setGeometry(QRect(90, 150, 161, 22))
        self.lblkelas = QLabel(self.frame)
        self.lblkelas.setObjectName(u"lblkelas")
        self.lblkelas.setGeometry(QRect(10, 180, 51, 20))
        self.cmbKelas = QComboBox(self.frame)
        self.cmbKelas.setObjectName(u"cmbKelas")
        self.cmbKelas.setGeometry(QRect(90, 180, 161, 22))
        self.btnSimpan = QPushButton(self.frame)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(30, 210, 56, 21))
        self.btnEdit = QPushButton(self.frame)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(100, 210, 56, 21))
        self.btnHapus = QPushButton(self.frame)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 210, 56, 21))
        self.btnRefresh = QPushButton(self.frame)
        self.btnRefresh.setObjectName(u"btnRefresh")
        self.btnRefresh.setGeometry(QRect(240, 210, 56, 21))
        self.tableWidget = QTableWidget(self.frame)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(10, 270, 341, 91))
        self.tableWidget.verticalHeader().setVisible(False)
        self.txtSearch = QLineEdit(self.frame)
        self.txtSearch.setObjectName(u"txtSearch")
        self.txtSearch.setGeometry(QRect(30, 240, 271, 20))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.lblID.setText(QCoreApplication.translate("Form", u" ID Siswa", None))
        self.lblNIS.setText(QCoreApplication.translate("Form", u"        NIS", None))
        self.lblnama.setText(QCoreApplication.translate("Form", u"Nama Siswa", None))
        self.lblkelamin.setText(QCoreApplication.translate("Form", u"Jenis Kelamin", None))
        self.lblalamat.setText(QCoreApplication.translate("Form", u" Alamat", None))
        self.lbltgl.setText(QCoreApplication.translate("Form", u"    Tanggal Lahir", None))
        self.lblkelas.setText(QCoreApplication.translate("Form", u"      Kelas", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.btnRefresh.setText(QCoreApplication.translate("Form", u"Refresh", None))
    # retranslateUi

