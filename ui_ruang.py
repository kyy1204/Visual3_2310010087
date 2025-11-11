# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ruang.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpinBox,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(475, 390)
        self.frame = QFrame(Form)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(10, 10, 491, 281))
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.txtIDRuang = QLineEdit(self.frame)
        self.txtIDRuang.setObjectName(u"txtIDRuang")
        self.txtIDRuang.setGeometry(QRect(100, 10, 161, 20))
        self.lblID = QLabel(self.frame)
        self.lblID.setObjectName(u"lblID")
        self.lblID.setGeometry(QRect(20, 10, 61, 16))
        self.lblNama = QLabel(self.frame)
        self.lblNama.setObjectName(u"lblNama")
        self.lblNama.setGeometry(QRect(10, 40, 81, 16))
        self.txtNamaRuang = QLineEdit(self.frame)
        self.txtNamaRuang.setObjectName(u"txtNamaRuang")
        self.txtNamaRuang.setGeometry(QRect(100, 40, 161, 20))
        self.lblRuang = QLabel(self.frame)
        self.lblRuang.setObjectName(u"lblRuang")
        self.lblRuang.setGeometry(QRect(10, 70, 71, 16))
        self.lblRuang.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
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
        self.spnKapasitas = QSpinBox(self.frame)
        self.spnKapasitas.setObjectName(u"spnKapasitas")
        self.spnKapasitas.setGeometry(QRect(100, 70, 161, 22))
        self.tableWidget = QTableWidget(self.frame)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(10, 170, 281, 111))
        self.tableWidget.verticalHeader().setVisible(False)
        self.txtSearchRuang = QLineEdit(self.frame)
        self.txtSearchRuang.setObjectName(u"txtSearchRuang")
        self.txtSearchRuang.setGeometry(QRect(20, 140, 271, 20))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.lblID.setText(QCoreApplication.translate("Form", u"   ID Ruang", None))
        self.lblNama.setText(QCoreApplication.translate("Form", u"   Nama Ruang", None))
        self.lblRuang.setText(QCoreApplication.translate("Form", u"      Kapasitas", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.btnRefresh.setText(QCoreApplication.translate("Form", u"Refresh", None))
    # retranslateUi

