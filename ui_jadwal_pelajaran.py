# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'jadwal_pelajaran.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QTimeEdit, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(508, 412)
        self.frame = QFrame(Form)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(20, 30, 481, 401))
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.txtID = QLineEdit(self.frame)
        self.txtID.setObjectName(u"txtID")
        self.txtID.setGeometry(QRect(100, 10, 161, 20))
        self.lblID = QLabel(self.frame)
        self.lblID.setObjectName(u"lblID")
        self.lblID.setGeometry(QRect(20, 10, 61, 16))
        self.lblKelas = QLabel(self.frame)
        self.lblKelas.setObjectName(u"lblKelas")
        self.lblKelas.setGeometry(QRect(10, 40, 61, 20))
        self.lblMapel = QLabel(self.frame)
        self.lblMapel.setObjectName(u"lblMapel")
        self.lblMapel.setGeometry(QRect(10, 70, 81, 16))
        self.lblGuru = QLabel(self.frame)
        self.lblGuru.setObjectName(u"lblGuru")
        self.lblGuru.setGeometry(QRect(10, 100, 71, 16))
        self.cmbKelas = QComboBox(self.frame)
        self.cmbKelas.setObjectName(u"cmbKelas")
        self.cmbKelas.setGeometry(QRect(100, 40, 161, 22))
        self.lblHari = QLabel(self.frame)
        self.lblHari.setObjectName(u"lblHari")
        self.lblHari.setGeometry(QRect(20, 130, 41, 16))
        self.lblMulai = QLabel(self.frame)
        self.lblMulai.setObjectName(u"lblMulai")
        self.lblMulai.setGeometry(QRect(0, 160, 91, 16))
        self.lblMulai.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.lblSelesai = QLabel(self.frame)
        self.lblSelesai.setObjectName(u"lblSelesai")
        self.lblSelesai.setGeometry(QRect(10, 190, 81, 20))
        self.btnSimpan = QPushButton(self.frame)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(30, 220, 56, 21))
        self.btnEdit = QPushButton(self.frame)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(100, 220, 56, 21))
        self.btnHapus = QPushButton(self.frame)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 220, 56, 21))
        self.btnRefresh = QPushButton(self.frame)
        self.btnRefresh.setObjectName(u"btnRefresh")
        self.btnRefresh.setGeometry(QRect(240, 220, 56, 21))
        self.cmbMapel = QComboBox(self.frame)
        self.cmbMapel.setObjectName(u"cmbMapel")
        self.cmbMapel.setGeometry(QRect(100, 70, 161, 22))
        self.cmbGuru = QComboBox(self.frame)
        self.cmbGuru.setObjectName(u"cmbGuru")
        self.cmbGuru.setGeometry(QRect(100, 100, 161, 22))
        self.cmbHari = QComboBox(self.frame)
        self.cmbHari.setObjectName(u"cmbHari")
        self.cmbHari.setGeometry(QRect(100, 130, 161, 22))
        self.timeMulai = QTimeEdit(self.frame)
        self.timeMulai.setObjectName(u"timeMulai")
        self.timeMulai.setGeometry(QRect(100, 160, 161, 22))
        self.timeSelesai = QTimeEdit(self.frame)
        self.timeSelesai.setObjectName(u"timeSelesai")
        self.timeSelesai.setGeometry(QRect(100, 190, 161, 22))
        self.tableWidget = QTableWidget(self.frame)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(10, 280, 451, 91))
        self.tableWidget.verticalHeader().setVisible(False)
        self.txtSearch = QLineEdit(self.frame)
        self.txtSearch.setObjectName(u"txtSearch")
        self.txtSearch.setGeometry(QRect(30, 250, 281, 20))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.lblID.setText(QCoreApplication.translate("Form", u" ID Jadwal", None))
        self.lblKelas.setText(QCoreApplication.translate("Form", u"        Kelas", None))
        self.lblMapel.setText(QCoreApplication.translate("Form", u"Mata Pelajaran", None))
        self.lblGuru.setText(QCoreApplication.translate("Form", u"        Guru", None))
        self.lblHari.setText(QCoreApplication.translate("Form", u"     Hari", None))
        self.lblMulai.setText(QCoreApplication.translate("Form", u"       Jam Mulai", None))
        self.lblSelesai.setText(QCoreApplication.translate("Form", u"    Jam Selesai", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.btnRefresh.setText(QCoreApplication.translate("Form", u"Refresh", None))
    # retranslateUi

