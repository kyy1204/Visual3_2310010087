# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mata_pelajaran.ui'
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
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(478, 372)
        self.frame = QFrame(Form)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(30, 30, 421, 331))
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.txtIDMapel = QLineEdit(self.frame)
        self.txtIDMapel.setObjectName(u"txtIDMapel")
        self.txtIDMapel.setGeometry(QRect(110, 10, 161, 20))
        self.lblID = QLabel(self.frame)
        self.lblID.setObjectName(u"lblID")
        self.lblID.setGeometry(QRect(30, 10, 61, 16))
        self.lblNama = QLabel(self.frame)
        self.lblNama.setObjectName(u"lblNama")
        self.lblNama.setGeometry(QRect(20, 40, 81, 16))
        self.txtNamaMapel = QLineEdit(self.frame)
        self.txtNamaMapel.setObjectName(u"txtNamaMapel")
        self.txtNamaMapel.setGeometry(QRect(110, 40, 161, 20))
        self.lblGuru = QLabel(self.frame)
        self.lblGuru.setObjectName(u"lblGuru")
        self.lblGuru.setGeometry(QRect(20, 70, 91, 16))
        self.lblGuru.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.btnSimpan = QPushButton(self.frame)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(30, 110, 56, 21))
        self.btnEdit = QPushButton(self.frame)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(100, 110, 56, 21))
        self.btnHapus = QPushButton(self.frame)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 110, 56, 21))
        self.btnRefresh = QPushButton(self.frame)
        self.btnRefresh.setObjectName(u"btnRefresh")
        self.btnRefresh.setGeometry(QRect(240, 110, 56, 21))
        self.cmbGuru = QComboBox(self.frame)
        self.cmbGuru.setObjectName(u"cmbGuru")
        self.cmbGuru.setGeometry(QRect(110, 70, 161, 22))
        self.tblMapel = QTableWidget(self.frame)
        self.tblMapel.setObjectName(u"tblMapel")
        self.tblMapel.setGeometry(QRect(10, 170, 321, 111))
        self.tblMapel.verticalHeader().setVisible(False)
        self.txtSearch = QLineEdit(self.frame)
        self.txtSearch.setObjectName(u"txtSearch")
        self.txtSearch.setGeometry(QRect(30, 140, 271, 20))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.lblID.setText(QCoreApplication.translate("Form", u"   ID Mapel", None))
        self.lblNama.setText(QCoreApplication.translate("Form", u"   Nama Mapel", None))
        self.lblGuru.setText(QCoreApplication.translate("Form", u"   Guru Pengajar", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.btnRefresh.setText(QCoreApplication.translate("Form", u"Refresh", None))
    # retranslateUi

