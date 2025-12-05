import sys
from PySide6.QtWidgets import QApplication

from componentes.demo4 import Demo4Window


def main():
    app = QApplication(sys.argv)
    w = Demo4Window()
    w.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
