# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'penebusan.ui'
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

class Ui_FormPenebusan(object):
    def setupUi(self, FormPenebusan):
        if not FormPenebusan.objectName():
            FormPenebusan.setObjectName(u"FormPenebusan")
        FormPenebusan.resize(750, 600)
        self.formLayoutWidget = QWidget(FormPenebusan)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(50, 20, 450, 250))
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

        self.editIDDesa = QLineEdit(self.formLayoutWidget)
        self.editIDDesa.setObjectName(u"editIDDesa")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editIDDesa)

        self.l3 = QLabel(self.formLayoutWidget)
        self.l3.setObjectName(u"l3")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.l3)

        self.editIDKec = QLineEdit(self.formLayoutWidget)
        self.editIDKec.setObjectName(u"editIDKec")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editIDKec)

        self.l4 = QLabel(self.formLayoutWidget)
        self.l4.setObjectName(u"l4")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.l4)

        self.editIDPetani = QLineEdit(self.formLayoutWidget)
        self.editIDPetani.setObjectName(u"editIDPetani")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.editIDPetani)

        self.l5 = QLabel(self.formLayoutWidget)
        self.l5.setObjectName(u"l5")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.l5)

        self.editNama = QLineEdit(self.formLayoutWidget)
        self.editNama.setObjectName(u"editNama")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.editNama)

        self.l6 = QLabel(self.formLayoutWidget)
        self.l6.setObjectName(u"l6")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.l6)

        self.editUPK = QLineEdit(self.formLayoutWidget)
        self.editUPK.setObjectName(u"editUPK")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.editUPK)

        self.l7 = QLabel(self.formLayoutWidget)
        self.l7.setObjectName(u"l7")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.LabelRole, self.l7)

        self.editUrea = QLineEdit(self.formLayoutWidget)
        self.editUrea.setObjectName(u"editUrea")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.FieldRole, self.editUrea)

        self.btnSimpan = QPushButton(FormPenebusan)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 290, 90, 29))
        self.btnHapus = QPushButton(FormPenebusan)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 290, 90, 29))
        self.btnUbah = QPushButton(FormPenebusan)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 290, 90, 29))
        self.btnBersih = QPushButton(FormPenebusan)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 290, 90, 29))
        self.tabelPenebusan = QTableWidget(FormPenebusan)
        if (self.tabelPenebusan.columnCount() < 7):
            self.tabelPenebusan.setColumnCount(7)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelPenebusan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelPenebusan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelPenebusan.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelPenebusan.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabelPenebusan.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tabelPenebusan.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tabelPenebusan.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        self.tabelPenebusan.setObjectName(u"tabelPenebusan")
        self.tabelPenebusan.setGeometry(QRect(50, 340, 650, 230))

        self.retranslateUi(FormPenebusan)

        QMetaObject.connectSlotsByName(FormPenebusan)
    # setupUi

    def retranslateUi(self, FormPenebusan):
        FormPenebusan.setWindowTitle(QCoreApplication.translate("FormPenebusan", u"Data Penebusan", None))
        self.l1.setText(QCoreApplication.translate("FormPenebusan", u"ID Penebusan", None))
        self.l2.setText(QCoreApplication.translate("FormPenebusan", u"ID Desa", None))
        self.l3.setText(QCoreApplication.translate("FormPenebusan", u"ID Kecamatan", None))
        self.l4.setText(QCoreApplication.translate("FormPenebusan", u"ID Petani", None))
        self.l5.setText(QCoreApplication.translate("FormPenebusan", u"Nama", None))
        self.l6.setText(QCoreApplication.translate("FormPenebusan", u"UPK", None))
        self.l7.setText(QCoreApplication.translate("FormPenebusan", u"Urea", None))
        self.btnSimpan.setText(QCoreApplication.translate("FormPenebusan", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("FormPenebusan", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("FormPenebusan", u"Ubah", None))
        self.btnBersih.setText(QCoreApplication.translate("FormPenebusan", u"Bersih", None))
        ___qtablewidgetitem = self.tabelPenebusan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormPenebusan", u"ID", None));
        ___qtablewidgetitem1 = self.tabelPenebusan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormPenebusan", u"Desa", None));
        ___qtablewidgetitem2 = self.tabelPenebusan.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormPenebusan", u"Kec", None));
        ___qtablewidgetitem3 = self.tabelPenebusan.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormPenebusan", u"Petani", None));
        ___qtablewidgetitem4 = self.tabelPenebusan.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("FormPenebusan", u"Nama", None));
        ___qtablewidgetitem5 = self.tabelPenebusan.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("FormPenebusan", u"UPK", None));
        ___qtablewidgetitem6 = self.tabelPenebusan.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("FormPenebusan", u"Urea", None));
    # retranslateUi

