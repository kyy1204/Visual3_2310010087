# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'nilai.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDoubleSpinBox, QFrame,
    QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QTableWidget, QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(447, 383)
        self.frame = QFrame(Form)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(10, 10, 421, 361))
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.txtID = QLineEdit(self.frame)
        self.txtID.setObjectName(u"txtID")
        self.txtID.setGeometry(QRect(90, 10, 161, 20))
        self.lblID = QLabel(self.frame)
        self.lblID.setObjectName(u"lblID")
        self.lblID.setGeometry(QRect(20, 10, 51, 16))
        self.lblSiswa = QLabel(self.frame)
        self.lblSiswa.setObjectName(u"lblSiswa")
        self.lblSiswa.setGeometry(QRect(10, 40, 61, 20))
        self.lblMapel = QLabel(self.frame)
        self.lblMapel.setObjectName(u"lblMapel")
        self.lblMapel.setGeometry(QRect(10, 70, 81, 16))
        self.lblTugas = QLabel(self.frame)
        self.lblTugas.setObjectName(u"lblTugas")
        self.lblTugas.setGeometry(QRect(10, 100, 71, 16))
        self.cmbSiswa = QComboBox(self.frame)
        self.cmbSiswa.setObjectName(u"cmbSiswa")
        self.cmbSiswa.setGeometry(QRect(90, 40, 161, 22))
        self.lblUTS = QLabel(self.frame)
        self.lblUTS.setObjectName(u"lblUTS")
        self.lblUTS.setGeometry(QRect(20, 130, 61, 16))
        self.lblUAS = QLabel(self.frame)
        self.lblUAS.setObjectName(u"lblUAS")
        self.lblUAS.setGeometry(QRect(10, 160, 81, 20))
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
        self.cmbMapel.setGeometry(QRect(90, 70, 161, 22))
        self.spinTugas = QDoubleSpinBox(self.frame)
        self.spinTugas.setObjectName(u"spinTugas")
        self.spinTugas.setGeometry(QRect(90, 100, 161, 22))
        self.spinUTS = QDoubleSpinBox(self.frame)
        self.spinUTS.setObjectName(u"spinUTS")
        self.spinUTS.setGeometry(QRect(90, 130, 161, 22))
        self.spinUAS = QDoubleSpinBox(self.frame)
        self.spinUAS.setObjectName(u"spinUAS")
        self.spinUAS.setGeometry(QRect(90, 160, 161, 22))
        self.lblRata = QLabel(self.frame)
        self.lblRata.setObjectName(u"lblRata")
        self.lblRata.setGeometry(QRect(10, 190, 81, 20))
        self.txtRata = QLineEdit(self.frame)
        self.txtRata.setObjectName(u"txtRata")
        self.txtRata.setGeometry(QRect(90, 190, 161, 20))
        self.tableWidget = QTableWidget(self.frame)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(10, 280, 341, 81))
        self.tableWidget.verticalHeader().setVisible(False)
        self.txtSearch = QLineEdit(self.frame)
        self.txtSearch.setObjectName(u"txtSearch")
        self.txtSearch.setGeometry(QRect(30, 250, 281, 20))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.lblID.setText(QCoreApplication.translate("Form", u"  ID Siswa", None))
        self.lblSiswa.setText(QCoreApplication.translate("Form", u"       SIswa", None))
        self.lblMapel.setText(QCoreApplication.translate("Form", u"Mata Pelajaran", None))
        self.lblTugas.setText(QCoreApplication.translate("Form", u"   Nilai Tugas", None))
        self.lblUTS.setText(QCoreApplication.translate("Form", u" Nilai UTS", None))
        self.lblUAS.setText(QCoreApplication.translate("Form", u"    Nilai UAS", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.btnRefresh.setText(QCoreApplication.translate("Form", u"Refresh", None))
        self.lblRata.setText(QCoreApplication.translate("Form", u"    Rata-rata", None))
    # retranslateUi

