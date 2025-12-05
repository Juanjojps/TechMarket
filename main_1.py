from PySide6.QtWidgets import QApplication
import sys

from componentes.demo1 import make_window


def main():
    app = QApplication(sys.argv)
    win = make_window()
    win.setWindowTitle("Mini 1 – Buscador de productos")
    win.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()