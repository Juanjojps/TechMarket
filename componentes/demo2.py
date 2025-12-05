from PySide6.QtWidgets import QMainWindow
from ui_TechMarket import Ui_MainWindow


class Demo2Window(QMainWindow, Ui_MainWindow):
    """Mini 2 – Componente Producto"""

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # ATRIBUTOS PRIVADOS con nombres DIFERENTES a los widgets
        self._producto_precio = 19.99
        self._producto_nombre = ""

        # Conectar señal
        self.btnActualizar.clicked.connect(self.actualizar_precio)

        # Inicializar UI
        self.actualizar_ui()

    @property
    def producto_precio(self):
        return self._producto_precio

    @producto_precio.setter
    def producto_precio(self, valor):
        self._producto_precio = valor
        self.actualizar_ui()

    @property
    def producto_nombre(self):
        return self._producto_nombre

    @producto_nombre.setter
    def producto_nombre(self, valor):
        self._producto_nombre = valor
        self.actualizar_ui()

    def actualizar_precio(self):
        self.producto_precio = 14.99

    def actualizar_ui(self):
        try:
            self.precio.setText(f"{self.producto_precio:.2f} €")
        except Exception:
            pass


def make_window():
    return Demo2Window()
