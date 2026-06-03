# import Modules
from PyQt5.QtCore import Qt
from PyQt5. QtWidgets import (QApplication, QWidget, QPushButton, QLabel, QVBoxLayout,
                              QHBoxLayout)
from random import choice

# Main app objects and setting
app = QApplication([])
main_window = QWidget()
main_window.setWindowTitle("Random")
main_window.resize(300, 200)

# Create all app objects
title = QLabel("Random Text")

Text1 = QLabel("?")
Text2 = QLabel("?")
Text3 = QLabel("?")
button1 = QPushButton("Click Me")
button2 = QPushButton("Click Me")
button3 = QPushButton("Click Me")

word = ["Skilled", "Gifted", "Creative", "Innovative", "Artistic", "Talented", "Proficient"]

# all design here
master_layout = QVBoxLayout()
row1 = QHBoxLayout()
row2 = QHBoxLayout()
row3 = QHBoxLayout()

row1.addWidget(title, alignment=Qt.AlignCenter)

row2.addWidget(Text1, alignment=Qt.AlignCenter)
row2.addWidget(Text2, alignment=Qt.AlignCenter)
row2.addWidget(Text3, alignment=Qt.AlignCenter)

row3.addWidget(button1)
row3.addWidget(button2)
row3.addWidget(button3)

master_layout.addLayout(row1)
master_layout.addLayout(row2)
master_layout.addLayout(row3)

main_window.setLayout(master_layout)

# Create functions

def random_text():
    my_word = choice(word)
    Text1.setText(my_word)

def random_text2():
    my_word = choice(word)
    Text2.setText(my_word)

def random_text3():
    my_word = choice(word)
    Text3.setText(my_word)

# events

button1.clicked.connect(random_text)
button2.clicked.connect(random_text2)
button3.clicked.connect(random_text3)


# Show/Run our app
main_window.show()
app.exec_()