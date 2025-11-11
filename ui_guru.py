# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'guru.ui'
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
    QTableWidget, QTableWidgetItem, QTextEdit, QWidget)

class Ui_actionGuru(object):
    def setupUi(self, actionGuru):
        if not actionGuru.objectName():
            actionGuru.setObjectName(u"actionGuru")
        actionGuru.resize(500, 381)
        self.frame = QFrame(actionGuru)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(0, 10, 481, 351))
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.txtID = QLineEdit(self.frame)
        self.txtID.setObjectName(u"txtID")
        self.txtID.setGeometry(QRect(90, 0, 161, 20))
        self.lblID = QLabel(self.frame)
        self.lblID.setObjectName(u"lblID")
        self.lblID.setGeometry(QRect(20, 0, 51, 16))
        self.lblNIP = QLabel(self.frame)
        self.lblNIP.setObjectName(u"lblNIP")
        self.lblNIP.setGeometry(QRect(10, 30, 51, 20))
        self.txtNIP = QLineEdit(self.frame)
        self.txtNIP.setObjectName(u"txtNIP")
        self.txtNIP.setGeometry(QRect(90, 30, 161, 20))
        self.lblNama = QLabel(self.frame)
        self.lblNama.setObjectName(u"lblNama")
        self.lblNama.setGeometry(QRect(10, 60, 71, 16))
        self.txtNama = QLineEdit(self.frame)
        self.txtNama.setObjectName(u"txtNama")
        self.txtNama.setGeometry(QRect(90, 60, 161, 20))
        self.lblkelamin = QLabel(self.frame)
        self.lblkelamin.setObjectName(u"lblkelamin")
        self.lblkelamin.setGeometry(QRect(10, 100, 71, 16))
        self.cmbKelamin = QComboBox(self.frame)
        self.cmbKelamin.addItem("")
        self.cmbKelamin.addItem("")
        self.cmbKelamin.setObjectName(u"cmbKelamin")
        self.cmbKelamin.setGeometry(QRect(90, 90, 161, 31))
        self.lblAlamat = QLabel(self.frame)
        self.lblAlamat.setObjectName(u"lblAlamat")
        self.lblAlamat.setGeometry(QRect(20, 130, 41, 16))
        self.lblTelp = QLabel(self.frame)
        self.lblTelp.setObjectName(u"lblTelp")
        self.lblTelp.setGeometry(QRect(10, 160, 81, 20))
        self.btnSimpan = QPushButton(self.frame)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(30, 190, 56, 21))
        self.btnEdit = QPushButton(self.frame)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(100, 190, 56, 21))
        self.btnHapus = QPushButton(self.frame)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 190, 56, 21))
        self.btnBersih = QPushButton(self.frame)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(240, 190, 56, 21))
        self.txtAlamat = QTextEdit(self.frame)
        self.txtAlamat.setObjectName(u"txtAlamat")
        self.txtAlamat.setGeometry(QRect(90, 130, 161, 20))
        self.txtTelp = QLineEdit(self.frame)
        self.txtTelp.setObjectName(u"txtTelp")
        self.txtTelp.setGeometry(QRect(90, 160, 161, 20))
        self.txtSearch = QLineEdit(self.frame)
        self.txtSearch.setObjectName(u"txtSearch")
        self.txtSearch.setGeometry(QRect(30, 220, 281, 20))
        self.tableWidget = QTableWidget(actionGuru)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(10, 260, 451, 111))
        self.tableWidget.verticalHeader().setVisible(False)

        self.retranslateUi(actionGuru)

        QMetaObject.connectSlotsByName(actionGuru)
    # setupUi

    def retranslateUi(self, actionGuru):
        actionGuru.setWindowTitle(QCoreApplication.translate("actionGuru", u"Form", None))
        self.lblID.setText(QCoreApplication.translate("actionGuru", u"  ID Guru", None))
        self.lblNIP.setText(QCoreApplication.translate("actionGuru", u"        NIP", None))
        self.lblNama.setText(QCoreApplication.translate("actionGuru", u"  Nama Guru", None))
        self.lblkelamin.setText(QCoreApplication.translate("actionGuru", u"Jenis Kelamin", None))
        self.cmbKelamin.setItemText(0, QCoreApplication.translate("actionGuru", u"Laki-laki", None))
        self.cmbKelamin.setItemText(1, QCoreApplication.translate("actionGuru", u"Perempuan", None))

        self.lblAlamat.setText(QCoreApplication.translate("actionGuru", u" Alamat", None))
        self.lblTelp.setText(QCoreApplication.translate("actionGuru", u" No. Telepon", None))
        self.btnSimpan.setText(QCoreApplication.translate("actionGuru", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("actionGuru", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("actionGuru", u"Hapus", None))
        self.btnBersih.setText(QCoreApplication.translate("actionGuru", u"Refresh", None))
    # retranslateUi

