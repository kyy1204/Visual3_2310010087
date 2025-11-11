# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'kelas.ui'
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
        Form.resize(502, 342)
        self.frame = QFrame(Form)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(30, 10, 431, 321))
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.txtIDKelas = QLineEdit(self.frame)
        self.txtIDKelas.setObjectName(u"txtIDKelas")
        self.txtIDKelas.setGeometry(QRect(90, 10, 161, 20))
        self.lblID = QLabel(self.frame)
        self.lblID.setObjectName(u"lblID")
        self.lblID.setGeometry(QRect(20, 10, 51, 16))
        self.lblNama = QLabel(self.frame)
        self.lblNama.setObjectName(u"lblNama")
        self.lblNama.setGeometry(QRect(10, 40, 71, 16))
        self.txtNamaKelas = QLineEdit(self.frame)
        self.txtNamaKelas.setObjectName(u"txtNamaKelas")
        self.txtNamaKelas.setGeometry(QRect(90, 40, 161, 20))
        self.lblRuang = QLabel(self.frame)
        self.lblRuang.setObjectName(u"lblRuang")
        self.lblRuang.setGeometry(QRect(10, 70, 71, 16))
        self.lblRuang.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.cmbRuang = QComboBox(self.frame)
        self.cmbRuang.setObjectName(u"cmbRuang")
        self.cmbRuang.setGeometry(QRect(90, 70, 161, 22))
        self.lblWali = QLabel(self.frame)
        self.lblWali.setObjectName(u"lblWali")
        self.lblWali.setGeometry(QRect(20, 100, 71, 16))
        self.btnSimpan = QPushButton(self.frame)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(30, 140, 56, 21))
        self.btnEdit = QPushButton(self.frame)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(100, 140, 56, 21))
        self.btnHapus = QPushButton(self.frame)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 140, 56, 21))
        self.btnRefresh = QPushButton(self.frame)
        self.btnRefresh.setObjectName(u"btnRefresh")
        self.btnRefresh.setGeometry(QRect(240, 140, 56, 21))
        self.cmbWaliKelas = QComboBox(self.frame)
        self.cmbWaliKelas.setObjectName(u"cmbWaliKelas")
        self.cmbWaliKelas.setGeometry(QRect(90, 100, 161, 22))
        self.tblKelas = QTableWidget(self.frame)
        self.tblKelas.setObjectName(u"tblKelas")
        self.tblKelas.setGeometry(QRect(10, 200, 331, 111))
        self.tblKelas.verticalHeader().setVisible(False)
        self.txtSearchKelas = QLineEdit(self.frame)
        self.txtSearchKelas.setObjectName(u"txtSearchKelas")
        self.txtSearchKelas.setGeometry(QRect(30, 170, 271, 20))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.lblID.setText(QCoreApplication.translate("Form", u"   ID Kelas", None))
        self.lblNama.setText(QCoreApplication.translate("Form", u"   Nama Kelas", None))
        self.lblRuang.setText(QCoreApplication.translate("Form", u"       Ruang", None))
        self.lblWali.setText(QCoreApplication.translate("Form", u"  Wali Kelas", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.btnRefresh.setText(QCoreApplication.translate("Form", u"Refresh", None))
    # retranslateUi

