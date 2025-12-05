import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton

from componentes.demo1 import make_window as make_demo1
from componentes.demo2 import make_window as make_demo2
from componentes.demo3 import make_window as make_demo3
from componentes.demo4 import make_window as make_demo4


class Selector(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Selector de demos - TechMarket")
        layout = QVBoxLayout(self)

        btn1 = QPushButton("Mini 1 - Buscador de productos")
        btn2 = QPushButton("Mini 2 - Componente Producto")
        btn3 = QPushButton("Mini 3 - Catálogo con buscador")
        btn4 = QPushButton("Mini 4 - Recursos (icono)")

        layout.addWidget(btn1)
        layout.addWidget(btn2)
        layout.addWidget(btn3)
        layout.addWidget(btn4)

        btn1.clicked.connect(lambda: self.open_demo(make_demo1))
        btn2.clicked.connect(lambda: self.open_demo(make_demo2))
        btn3.clicked.connect(lambda: self.open_demo(make_demo3))
        btn4.clicked.connect(lambda: self.open_demo(make_demo4))

        # keep references to opened windows
        self._opened = []

    def open_demo(self, make_func):
        win = make_func()
        win.show()
        self._opened.append(win)


def main():
    app = QApplication(sys.argv)
    selector = Selector()
    selector.resize(360, 200)
    selector.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
