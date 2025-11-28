import sqlite3
from PyQt6.QtWidgets import QApplication, QPushButton, QLineEdit, QTableWidget, QWidget
from  PyQt6 import uic
import sys

con = sqlite3.connect("films.db")
class MyWidget(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi('design.ui', self)
        db = ''
    def enter_button(self):



if __name__ == '__main__':
    app = QApplication(sys.argv)
    # Styles activation
    window = MyWidget()
    window.show()
    sys.exit(app.exec())