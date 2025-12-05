from PySide6.QtWidgets import QApplication
import sys

from componentes.demo2 import make_window


def main():
    app = QApplication(sys.argv)
    win = make_window()
    win.setWindowTitle("Mini 2 – Componente Producto")
    win.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()