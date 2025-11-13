# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'petani.ui'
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

class Ui_FormPetani(object):
    def setupUi(self, FormPetani):
        if not FormPetani.objectName():
            FormPetani.setObjectName(u"FormPetani")
        FormPetani.resize(650, 500)
        self.formLayoutWidget = QWidget(FormPetani)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(50, 20, 450, 180))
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

        self.editNIK = QLineEdit(self.formLayoutWidget)
        self.editNIK.setObjectName(u"editNIK")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editNIK)

        self.l3 = QLabel(self.formLayoutWidget)
        self.l3.setObjectName(u"l3")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.l3)

        self.editNama = QLineEdit(self.formLayoutWidget)
        self.editNama.setObjectName(u"editNama")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editNama)

        self.l4 = QLabel(self.formLayoutWidget)
        self.l4.setObjectName(u"l4")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.l4)

        self.editTelp = QLineEdit(self.formLayoutWidget)
        self.editTelp.setObjectName(u"editTelp")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.editTelp)

        self.l5 = QLabel(self.formLayoutWidget)
        self.l5.setObjectName(u"l5")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.l5)

        self.editLahan = QLineEdit(self.formLayoutWidget)
        self.editLahan.setObjectName(u"editLahan")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.editLahan)

        self.btnSimpan = QPushButton(FormPetani)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 220, 90, 29))
        self.btnHapus = QPushButton(FormPetani)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 220, 90, 29))
        self.btnUbah = QPushButton(FormPetani)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 220, 90, 29))
        self.btnBersih = QPushButton(FormPetani)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 220, 90, 29))
        self.tabelPetani = QTableWidget(FormPetani)
        if (self.tabelPetani.columnCount() < 5):
            self.tabelPetani.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelPetani.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelPetani.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelPetani.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelPetani.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabelPetani.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tabelPetani.setObjectName(u"tabelPetani")
        self.tabelPetani.setGeometry(QRect(50, 270, 550, 200))

        self.retranslateUi(FormPetani)

        QMetaObject.connectSlotsByName(FormPetani)
    # setupUi

    def retranslateUi(self, FormPetani):
        FormPetani.setWindowTitle(QCoreApplication.translate("FormPetani", u"Data Petani", None))
        self.l1.setText(QCoreApplication.translate("FormPetani", u"ID Petani", None))
        self.l2.setText(QCoreApplication.translate("FormPetani", u"NIK", None))
        self.l3.setText(QCoreApplication.translate("FormPetani", u"Nama", None))
        self.l4.setText(QCoreApplication.translate("FormPetani", u"Telepon", None))
        self.l5.setText(QCoreApplication.translate("FormPetani", u"Jumlah Lahan", None))
        self.btnSimpan.setText(QCoreApplication.translate("FormPetani", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("FormPetani", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("FormPetani", u"Ubah", None))
        self.btnBersih.setText(QCoreApplication.translate("FormPetani", u"Bersih", None))
        ___qtablewidgetitem = self.tabelPetani.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormPetani", u"ID", None));
        ___qtablewidgetitem1 = self.tabelPetani.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormPetani", u"NIK", None));
        ___qtablewidgetitem2 = self.tabelPetani.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormPetani", u"Nama", None));
        ___qtablewidgetitem3 = self.tabelPetani.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormPetani", u"Telp", None));
        ___qtablewidgetitem4 = self.tabelPetani.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("FormPetani", u"Lahan", None));
    # retranslateUi

