# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.actionGuru = QAction(MainWindow)
        self.actionGuru.setObjectName(u"actionGuru")
        self.actionRuang = QAction(MainWindow)
        self.actionRuang.setObjectName(u"actionRuang")
        self.actionKelas = QAction(MainWindow)
        self.actionKelas.setObjectName(u"actionKelas")
        self.actionMata_pelajaran = QAction(MainWindow)
        self.actionMata_pelajaran.setObjectName(u"actionMata_pelajaran")
        self.actionSiswa = QAction(MainWindow)
        self.actionSiswa.setObjectName(u"actionSiswa")
        self.actionJadwal_pelajaran = QAction(MainWindow)
        self.actionJadwal_pelajaran.setObjectName(u"actionJadwal_pelajaran")
        self.actionNilai = QAction(MainWindow)
        self.actionNilai.setObjectName(u"actionNilai")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 18))
        self.menuGuru = QMenu(self.menubar)
        self.menuGuru.setObjectName(u"menuGuru")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuGuru.menuAction())
        self.menuGuru.addAction(self.actionGuru)
        self.menuGuru.addAction(self.actionRuang)
        self.menuGuru.addAction(self.actionKelas)
        self.menuGuru.addAction(self.actionMata_pelajaran)
        self.menuGuru.addAction(self.actionSiswa)
        self.menuGuru.addAction(self.actionJadwal_pelajaran)
        self.menuGuru.addAction(self.actionNilai)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionGuru.setText(QCoreApplication.translate("MainWindow", u"Guru", None))
        self.actionRuang.setText(QCoreApplication.translate("MainWindow", u"Ruang", None))
        self.actionKelas.setText(QCoreApplication.translate("MainWindow", u"Kelas", None))
        self.actionMata_pelajaran.setText(QCoreApplication.translate("MainWindow", u"Mata_pelajaran", None))
        self.actionSiswa.setText(QCoreApplication.translate("MainWindow", u"Siswa", None))
        self.actionJadwal_pelajaran.setText(QCoreApplication.translate("MainWindow", u"Jadwal_pelajaran", None))
        self.actionNilai.setText(QCoreApplication.translate("MainWindow", u"Nilai", None))
        self.menuGuru.setTitle(QCoreApplication.translate("MainWindow", u"Halaman Aplikasi", None))
    # retranslateUi

