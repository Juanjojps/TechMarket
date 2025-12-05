from PySide6.QtWidgets import QMainWindow, QWidget, QLabel, QVBoxLayout, QHBoxLayout
from ui_TechMarket import Ui_MainWindow


class Demo3Window(QMainWindow, Ui_MainWindow):
    """Mini 3 – Catálogo con buscador"""

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # Layout dentro del widget del scroll creado por el .ui
        container = self.scrollAreaWidgetContents
        self._catalog_layout = QVBoxLayout(container)
        self._catalog_layout.setContentsMargins(6, 6, 6, 6)
        self._catalog_layout.setSpacing(8)

        ejemplos = [
            ("Portátil ZenAir", "799 €"),
            ("Ratón Ergonomic", "25 €"),
            ("Teclado Gamer RGB", "99 €"),
            ("Monitor Curvo 27''", "249 €"),
            ("Webcam 4K", "120 €"),
        ]

        self._rows = []
        for nombre, precio in ejemplos:
            row = QWidget()
            hl = QHBoxLayout(row)
            lbl_nombre = QLabel(nombre)
            lbl_precio = QLabel(precio)
            hl.addWidget(lbl_nombre)
            hl.addStretch(1)
            hl.addWidget(lbl_precio)
            self._catalog_layout.addWidget(row)
            self._rows.append((row, lbl_nombre))

        self.lineEditCatalogo.textChanged.connect(self._filtrar)

    def _filtrar(self, texto: str):
        t = (texto or "").strip().lower()
        for row, lbl_nombre in self._rows:
            name = (lbl_nombre.text() or "").lower()
            row.setVisible(t in name)


def make_window():
    return Demo3Window()
