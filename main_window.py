from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QLineEdit)

from intructions import *

app = QApplication([])
main_window = QLabel()
main_window.setWindowTitle('Test de Ruffier')
main_window.resize(800, 600)

# WIDGETS
txt_bienvenida = QLabel(bienvenida)
txt_descripcion = QLabel(descripcion_prueba)
boton = QPushButton('Iniciar Prueba')
# OPCIONAL 
# input_nombre = QLineEdit('Ingrese su nombre')
# input_edad = QLineEdit('Ingrese su edad')

# DISEÑO
main_layout = QVBoxLayout()
main_layout.addWidget(txt_bienvenida, alignment=Qt.AlignLeft)
main_layout.addWidget(txt_descripcion, alignment=Qt.AlignLeft)
main_layout.addWidget(boton, alignment=Qt.AlignCenter)

main_window.setLayout(main_layout)

main_window.show()
app.exec_()
