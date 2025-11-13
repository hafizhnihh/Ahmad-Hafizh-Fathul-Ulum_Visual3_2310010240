# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'kecamatan.ui'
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
from PySide6.QtWidgets import (QApplication, QFormLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_FormKecamatan(object):
    def setupUi(self, FormKecamatan):
        if not FormKecamatan.objectName():
            FormKecamatan.setObjectName(u"FormKecamatan")
        FormKecamatan.resize(500, 400)
        self.formLayoutWidget = QWidget(FormKecamatan)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(50, 20, 400, 80))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.l1 = QLabel(self.formLayoutWidget)
        self.l1.setObjectName(u"l1")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.l1)

        self.editID = QLineEdit(self.formLayoutWidget)
        self.editID.setObjectName(u"editID")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editID)

        self.l2 = QLabel(self.formLayoutWidget)
        self.l2.setObjectName(u"l2")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.l2)

        self.editNama = QLineEdit(self.formLayoutWidget)
        self.editNama.setObjectName(u"editNama")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editNama)

        self.btnSimpan = QPushButton(FormKecamatan)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 120, 90, 29))
        self.btnHapus = QPushButton(FormKecamatan)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 120, 90, 29))
        self.btnUbah = QPushButton(FormKecamatan)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 120, 90, 29))
        self.btnBersih = QPushButton(FormKecamatan)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 120, 90, 29))
        self.tabelKecamatan = QTableWidget(FormKecamatan)
        if (self.tabelKecamatan.columnCount() < 2):
            self.tabelKecamatan.setColumnCount(2)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelKecamatan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelKecamatan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        self.tabelKecamatan.setObjectName(u"tabelKecamatan")
        self.tabelKecamatan.setGeometry(QRect(50, 170, 430, 200))

        self.retranslateUi(FormKecamatan)

        QMetaObject.connectSlotsByName(FormKecamatan)
    # setupUi

    def retranslateUi(self, FormKecamatan):
        FormKecamatan.setWindowTitle(QCoreApplication.translate("FormKecamatan", u"Data Kecamatan", None))
        self.l1.setText(QCoreApplication.translate("FormKecamatan", u"ID Kecamatan", None))
        self.l2.setText(QCoreApplication.translate("FormKecamatan", u"Nama Kecamatan", None))
        self.btnSimpan.setText(QCoreApplication.translate("FormKecamatan", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("FormKecamatan", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("FormKecamatan", u"Ubah", None))
        self.btnBersih.setText(QCoreApplication.translate("FormKecamatan", u"Bersih", None))
        ___qtablewidgetitem = self.tabelKecamatan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormKecamatan", u"ID Kecamatan", None));
        ___qtablewidgetitem1 = self.tabelKecamatan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormKecamatan", u"Nama Kecamatan", None));
    # retranslateUi

