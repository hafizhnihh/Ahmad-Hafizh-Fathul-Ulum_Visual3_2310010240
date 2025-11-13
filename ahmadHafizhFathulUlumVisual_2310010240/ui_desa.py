# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'desa.ui'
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

class Ui_FormDesa(object):
    def setupUi(self, FormDesa):
        if not FormDesa.objectName():
            FormDesa.setObjectName(u"FormDesa")
        FormDesa.resize(500, 400)
        self.formLayoutWidget = QWidget(FormDesa)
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

        self.btnSimpan = QPushButton(FormDesa)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 120, 90, 29))
        self.btnHapus = QPushButton(FormDesa)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 120, 90, 29))
        self.btnUbah = QPushButton(FormDesa)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 120, 90, 29))
        self.btnBersih = QPushButton(FormDesa)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 120, 90, 29))
        self.tabelDesa = QTableWidget(FormDesa)
        if (self.tabelDesa.columnCount() < 2):
            self.tabelDesa.setColumnCount(2)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelDesa.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelDesa.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        self.tabelDesa.setObjectName(u"tabelDesa")
        self.tabelDesa.setGeometry(QRect(50, 170, 430, 200))

        self.retranslateUi(FormDesa)

        QMetaObject.connectSlotsByName(FormDesa)
    # setupUi

    def retranslateUi(self, FormDesa):
        FormDesa.setWindowTitle(QCoreApplication.translate("FormDesa", u"Data Desa", None))
        self.l1.setText(QCoreApplication.translate("FormDesa", u"ID Desa", None))
        self.l2.setText(QCoreApplication.translate("FormDesa", u"Nama Desa", None))
        self.btnSimpan.setText(QCoreApplication.translate("FormDesa", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("FormDesa", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("FormDesa", u"Ubah", None))
        self.btnBersih.setText(QCoreApplication.translate("FormDesa", u"Bersih", None))
        ___qtablewidgetitem = self.tabelDesa.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormDesa", u"ID Desa", None));
        ___qtablewidgetitem1 = self.tabelDesa.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormDesa", u"Nama Desa", None));
    # retranslateUi

