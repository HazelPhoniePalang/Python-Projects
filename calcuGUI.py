# all import
import sys

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton, QLabel,
                             QVBoxLayout, QHBoxLayout, QGridLayout, QLineEdit)

# main app objects and settings
app = QApplication([])
window = QWidget()
window.setWindowTitle("Calculator")
window.resize(430, 600)

# design your layout, add widgets to the screen


# set the final layout to the main window


# show and execute the app
window.show()
app.exec_()