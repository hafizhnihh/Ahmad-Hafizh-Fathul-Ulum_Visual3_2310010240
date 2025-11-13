# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud

class Penebusan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        loader = QUiLoader()
        self.ui = loader.load(QFile("penebusan.ui"), self)
        self.aksi = crud()
        self.tampilData()
        self.ui.btnSimpan.clicked.connect(self.simpan)
        self.ui.btnUbah.clicked.connect(self.ubah)
        self.ui.btnHapus.clicked.connect(self.hapus)
        self.ui.btnBersih.clicked.connect(self.bersih)

    def bersih(self):
        self.ui.editID.clear()
        self.ui.editIDDesa.clear()
        self.ui.editIDKec.clear()
        self.ui.editIDPetani.clear()
        self.ui.editNama.clear()
        self.ui.editUPK.clear()
        self.ui.editUrea.clear()

    def simpan(self):
        if not self.ui.editID.text():
            QMessageBox.warning(self, "Eror", "ID Kosong")
            return
        self.aksi.simpanPenebusan(
            self.ui.editID.text(), self.ui.editIDDesa.text(), self.ui.editIDKec.text(),
            self.ui.editIDPetani.text(), self.ui.editNama.text(), self.ui.editUPK.text(),
            self.ui.editUrea.text()
        )
        self.tampilData()
        self.bersih()

    def ubah(self):
        self.aksi.ubahPenebusan(
            self.ui.editID.text(), self.ui.editIDDesa.text(), self.ui.editIDKec.text(),
            self.ui.editIDPetani.text(), self.ui.editNama.text(), self.ui.editUPK.text(),
            self.ui.editUrea.text()
        )
        self.tampilData()
        self.bersih()

    def hapus(self):
        self.aksi.hapusPenebusan(self.ui.editID.text())
        self.tampilData()
        self.bersih()

    def tampilData(self):
        data = self.aksi.dataPenebusan()
        self.ui.tabelPenebusan.setRowCount(0)
        for i, row in enumerate(data):
            self.ui.tabelPenebusan.insertRow(i)
            self.ui.tabelPenebusan.setItem(i, 0, QTableWidgetItem(str(row['id_penebusan'])))
            self.ui.tabelPenebusan.setItem(i, 1, QTableWidgetItem(str(row['id_desa'])))
            self.ui.tabelPenebusan.setItem(i, 2, QTableWidgetItem(str(row['id_kecamatan'])))
            self.ui.tabelPenebusan.setItem(i, 3, QTableWidgetItem(str(row['id_petani'])))
            self.ui.tabelPenebusan.setItem(i, 4, QTableWidgetItem(str(row['nama'])))
            self.ui.tabelPenebusan.setItem(i, 5, QTableWidgetItem(str(row['upk'])))
            self.ui.tabelPenebusan.setItem(i, 6, QTableWidgetItem(str(row['urea'])))
