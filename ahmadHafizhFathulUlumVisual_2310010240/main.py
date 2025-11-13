# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader

from desa import Desa
from kecamatan import Kecamatan
from petani import Petani
from penebusan import Penebusan

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        loader = QUiLoader()
        self.ui = loader.load(QFile("main.ui"), self)

        self.ui.actionDesa.triggered.connect(self.buka_desa)
        self.ui.actionKecamatan.triggered.connect(self.buka_kecamatan)
        self.ui.actionPetani.triggered.connect(self.buka_petani)
        self.ui.actionPenebusan.triggered.connect(self.buka_penebusan)

    def buka_desa(self):
        self.window_desa = Desa()
        self.window_desa.show()

    def buka_kecamatan(self):
        self.window_kecamatan = Kecamatan()
        self.window_kecamatan.show()

    def buka_petani(self):
        self.window_petani = Petani()
        self.window_petani.show()

    def buka_penebusan(self):
        self.window_penebusan = Penebusan()
        self.window_penebusan.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.ui.show()
    sys.exit(app.exec())
