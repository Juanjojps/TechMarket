import os
import sys
from PySide6.QtWidgets import QMainWindow
from PySide6.QtGui import QIcon, QPixmap

# Try to import compiled resources; if running from subfolder, add project root to sys.path
try:
    import recursos_rc  # noqa: F401
except Exception:
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    if root not in sys.path:
        sys.path.insert(0, root)
    import recursos_rc  # noqa: F401


class Demo4Window(QMainWindow):
    """Ventana mínima que muestra el icono cargado desde recursos.

    Uso:
        from componentes.demo4 import Demo4Window
        w = Demo4Window()
        w.show()
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Demo 4 – Recursos")
        ico = self.load_icon()
        if not ico.isNull():
            self.setWindowIcon(ico)
        self.resize(480, 240)

    @staticmethod
    def load_icon():
        """Carga el icono primero desde recursos, luego desde disco como fallback."""
        ico = QIcon(":/icons/Peppa.png")
        if not ico.isNull():
            return ico
        path = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "icons", "Peppa.png"))
        pm = QPixmap(path)
        return QIcon(pm) if not pm.isNull() else QIcon()


def make_window():
    """Factory pequeña para compatibilidad con los otros demos."""
    return Demo4Window()

    