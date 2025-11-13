# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud

class Petani(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        loader = QUiLoader()
        self.ui = loader.load(QFile("petani.ui"), self)
        self.aksi = crud()
        self.tampilData()
        self.ui.btnSimpan.clicked.connect(self.simpan)
        self.ui.btnUbah.clicked.connect(self.ubah)
        self.ui.btnHapus.clicked.connect(self.hapus)
        self.ui.btnBersih.clicked.connect(self.bersih)

    def bersih(self):
        self.ui.editID.clear()
        self.ui.editNIK.clear()
        self.ui.editNama.clear()
        self.ui.editTelp.clear()
        self.ui.editLahan.clear()

    def simpan(self):
        if not self.ui.editID.text():
            QMessageBox.warning(self, "Eror", "ID Kosong")
            return
        self.aksi.simpanPetani(
            self.ui.editID.text(), self.ui.editNIK.text(), self.ui.editNama.text(),
            self.ui.editTelp.text(), self.ui.editLahan.text()
        )
        self.tampilData()
        self.bersih()

    def ubah(self):
        self.aksi.ubahPetani(
            self.ui.editID.text(), self.ui.editNIK.text(), self.ui.editNama.text(),
            self.ui.editTelp.text(), self.ui.editLahan.text()
        )
        self.tampilData()
        self.bersih()

    def hapus(self):
        self.aksi.hapusPetani(self.ui.editID.text())
        self.tampilData()
        self.bersih()

    def tampilData(self):
        data = self.aksi.dataPetani()
        self.ui.tabelPetani.setRowCount(0)
        for i, row in enumerate(data):
            self.ui.tabelPetani.insertRow(i)
            self.ui.tabelPetani.setItem(i, 0, QTableWidgetItem(str(row['id_petani'])))
            self.ui.tabelPetani.setItem(i, 1, QTableWidgetItem(str(row['nik'])))
            self.ui.tabelPetani.setItem(i, 2, QTableWidgetItem(str(row['nama'])))
            self.ui.tabelPetani.setItem(i, 3, QTableWidgetItem(str(row['telpon'])))
            self.ui.tabelPetani.setItem(i, 4, QTableWidgetItem(str(row['jumlah_lahan'])))
