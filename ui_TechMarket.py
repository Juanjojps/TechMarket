# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'TechMarket_ui.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QLineEdit,
    QMainWindow, QMenuBar, QPushButton, QScrollArea,
    QSizePolicy, QStatusBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(961, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.lineEdit = QLineEdit(self.centralwidget)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setGeometry(QRect(170, 30, 113, 22))
        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(110, 100, 211, 201))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.raton = QLabel(self.verticalLayoutWidget)
        self.raton.setObjectName(u"raton")

        self.verticalLayout.addWidget(self.raton)

        self.teclado = QLabel(self.verticalLayoutWidget)
        self.teclado.setObjectName(u"teclado")

        self.verticalLayout.addWidget(self.teclado)

        self.auriculares = QLabel(self.verticalLayoutWidget)
        self.auriculares.setObjectName(u"auriculares")

        self.verticalLayout.addWidget(self.auriculares)

        self.monitor = QLabel(self.verticalLayoutWidget)
        self.monitor.setObjectName(u"monitor")

        self.verticalLayout.addWidget(self.monitor)

        self.portatil = QLabel(self.verticalLayoutWidget)
        self.portatil.setObjectName(u"portatil")

        self.verticalLayout.addWidget(self.portatil)

        self.labelProductos = QLabel(self.centralwidget)
        self.labelProductos.setObjectName(u"labelProductos")
        self.labelProductos.setGeometry(QRect(450, 0, 191, 71))
        font = QFont()
        font.setPointSize(24)
        self.labelProductos.setFont(font)
        self.horizontalLayoutWidget = QWidget(self.centralwidget)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(380, 120, 371, 51))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setSpacing(10)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(10, 10, 10, 10)
        self.producto = QLabel(self.horizontalLayoutWidget)
        self.producto.setObjectName(u"producto")

        self.horizontalLayout.addWidget(self.producto)

        self.precio = QLabel(self.horizontalLayoutWidget)
        self.precio.setObjectName(u"precio")

        self.horizontalLayout.addWidget(self.precio)

        self.btnActualizar = QPushButton(self.horizontalLayoutWidget)
        self.btnActualizar.setObjectName(u"btnActualizar")

        self.horizontalLayout.addWidget(self.btnActualizar)

        self.label_6 = QLabel(self.centralwidget)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(460, 230, 191, 71))
        self.label_6.setFont(font)
        self.scrollArea = QScrollArea(self.centralwidget)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setGeometry(QRect(400, 360, 281, 171))
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 279, 169))
        self.scrollArea.setWidget(self.scrollAreaWidgetContents)
        self.lineEditCatalogo = QLineEdit(self.centralwidget)
        self.lineEditCatalogo.setObjectName(u"lineEditCatalogo")
        self.lineEditCatalogo.setGeometry(QRect(440, 300, 181, 22))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 961, 33))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.raton.setText(QCoreApplication.translate("MainWindow", u"Rat\u00f3n \u00d3ptico Pro", None))
        self.teclado.setText(QCoreApplication.translate("MainWindow", u"Teclado Mec\u00e1nico RGB", None))
        self.auriculares.setText(QCoreApplication.translate("MainWindow", u"Auriculares Bass", None))
        self.monitor.setText(QCoreApplication.translate("MainWindow", u"Monitor UltraWide", None))
        self.portatil.setText(QCoreApplication.translate("MainWindow", u"Port\u00e1til ZenAir", None))
        self.labelProductos.setText(QCoreApplication.translate("MainWindow", u"Productos", None))
        self.producto.setText(QCoreApplication.translate("MainWindow", u"Rat\u00f3n \u00d3ptico Pro", None))
        self.precio.setText(QCoreApplication.translate("MainWindow", u"19.99\u20ac", None))
        self.btnActualizar.setText(QCoreApplication.translate("MainWindow", u"Actualizar precio", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Cat\u00e1logo", None))
    # retranslateUi

