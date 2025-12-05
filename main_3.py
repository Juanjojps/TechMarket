import sys
from PySide6.QtWidgets import QMainWindow, QApplication, QLabel, QLineEdit, QVBoxLayout, QWidget
from ui_TechMarket import Ui_MainWindow  # importado desde el .py generado

class Ventana(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)  # crea todos los widgets del .ui
        self.setCentralWidget(self.centralwidget)

        # guardaremos filas (row_widget, label_nombre) para filtrar limpiamente
        self._rows = []

        self.configurar_scroll()

        productos = [
            "Portátil ZenAir – 799 €",
            "Ratón Ergonomic – 25 €",
            "Teclado Gamer RGB – 99 €", 
            "Monitor Curvo 27 – 249 €",
            "Webcam 4K – 120 €",
            "Auriculares Inalámbricos – 150 €",
            "Disco Duro Externo 1TB – 80 €",
            "Memoria RAM 16GB – 70 €",
            "Placa Base ATX – 200 €",
            "Fuente de Alimentación 600W – 90 €"
        ]

        self.agregar_productos(productos)

        # ✅ CONECTAR CORRECTAMENTE (sin parámetro)
        self.lineEditCatalogo.textChanged.connect(self.filtrar_productos)

    def configurar_scroll(self):
        contenido = QWidget()
        self.layout = QVBoxLayout(contenido)
        self.scrollArea.setWidget(contenido)
        self.scrollArea.setWidgetResizable(True)

    def agregar_productos(self, productos):
        from PySide6.QtWidgets import QHBoxLayout

        for producto in productos:
            # cada producto en una fila (widget) para ocultar/mostrar la fila completa
            row = QWidget()
            h = QHBoxLayout(row)
            label = QLabel(producto)
            h.addWidget(label)
            h.addStretch(1)
            self.layout.addWidget(row)
            # almacenar la fila y el label nombre para filtrar
            self._rows.append((row, label))

    def filtrar_productos(self):
        # Obtener texto de búsqueda
        texto_busqueda = (self.lineEditCatalogo.text() or "").strip().lower()

        # Filtrar las filas por el texto del label
        from PySide6.QtWidgets import QApplication
        import sys

        from componentes.demo3 import make_window


        def main():
            app = QApplication(sys.argv)
            win = make_window()
            win.setWindowTitle("Mini 3 – Catálogo con buscador")
            win.resize(800, 600)
            win.show()
            sys.exit(app.exec())


        if __name__ == '__main__':
            main()