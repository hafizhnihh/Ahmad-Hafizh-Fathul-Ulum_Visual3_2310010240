# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud

class Kecamatan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        loader = QUiLoader()
        self.ui = loader.load(QFile("kecamatan.ui"), self)
        self.aksi = crud()
        self.tampilData()
        self.ui.btnSimpan.clicked.connect(self.simpan)
        self.ui.btnUbah.clicked.connect(self.ubah)
        self.ui.btnHapus.clicked.connect(self.hapus)
        self.ui.btnBersih.clicked.connect(self.bersih)

    def bersih(self):
        self.ui.editID.clear()
        self.ui.editNama.clear()

    def simpan(self):
        if not self.ui.editID.text():
            QMessageBox.warning(self, "Eror", "ID Kosong")
            return
        self.aksi.simpanKecamatan(self.ui.editID.text(), self.ui.editNama.text())
        self.tampilData()
        self.bersih()

    def ubah(self):
        self.aksi.ubahKecamatan(self.ui.editID.text(), self.ui.editNama.text())
        self.tampilData()
        self.bersih()

    def hapus(self):
        self.aksi.hapusKecamatan(self.ui.editID.text())
        self.tampilData()
        self.bersih()

    def tampilData(self):
        data = self.aksi.dataKecamatan()
        self.ui.tabelKecamatan.setRowCount(0)
        for i, row in enumerate(data):
            self.ui.tabelKecamatan.insertRow(i)
            self.ui.tabelKecamatan.setItem(i, 0, QTableWidgetItem(str(row['id_kecamatan'])))
            self.ui.tabelKecamatan.setItem(i, 1, QTableWidgetItem(str(row['nama'])))
