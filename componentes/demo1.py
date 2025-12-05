import sys
from PySide6.QtWidgets import QMainWindow
from ui_TechMarket import Ui_MainWindow


class Demo1Window(QMainWindow, Ui_MainWindow):
    """Mini 1 – Buscador de productos"""

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        # conectar búsqueda
        self.lineEdit.textChanged.connect(self.filtrar_productos)

        self.labels_productos = [
            self.raton,
            self.teclado,
            self.monitor,
            self.auriculares,
            self.portatil,
        ]

    def filtrar_productos(self):
        texto = (self.lineEdit.text() or "").lower()
        for label in self.labels_productos:
            label.setVisible(texto in label.text().lower())


def make_window():
    return Demo1Window()
