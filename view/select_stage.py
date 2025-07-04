from PyQt5 import QtCore, QtGui, QtWidgets, uic
from PyQt5.QtWidgets import QApplication, QMainWindow, QDesktopWidget

import sys
from PyQt5.QtCore import pyqtSignal

class SelectStage(QtWidgets.QMainWindow):
    stringSent = pyqtSignal(str)

    def __init__(self):
        super(SelectStage, self).__init__()
        uic.loadUi('ui/select_stage.ui', self)

        self.selected_stage = None
        #self.center()

        self.stage0_button = self.findChild(QtWidgets.QPushButton, 'stage0_button')
        self.stage1_button = self.findChild(QtWidgets.QPushButton, 'stage1_button')
        self.stage2_button = self.findChild(QtWidgets.QPushButton, 'stage2_button')
        self.stage3_button = self.findChild(QtWidgets.QPushButton, 'stage3_button')

        if self.stage0_button:
            self.stage0_button.clicked.connect(self.stage_button_clicked)

        if self.stage1_button:
            self.stage1_button.clicked.connect(self.stage_button_clicked)

        if self.stage2_button:
            self.stage2_button.clicked.connect(self.stage_button_clicked)

        if self.stage3_button:
            self.stage3_button.clicked.connect(self.stage_button_clicked)
    """
    def center(self):
        # Ekranın boyutlarını al
        screen = QDesktopWidget().screenGeometry()
        size = self.geometry()

        # Pencereyi ekranın tam ortasında konumlandır
        x = (screen.width() - size.width()) // 2
        y = (screen.height() - size.height()) // 2
        self.move(x, y)
    """ 

    def stage_button_clicked(self):
        sender = self.sender()

        if sender == self.stage1_button:
            self.selected_stage = "stage1"
        elif sender == self.stage2_button:
            self.selected_stage = "stage2"
        elif sender == self.stage3_button:
            self.selected_stage = "stage3"
        elif sender == self.stage0_button:
            self.selected_stage = "stage0"

        self.stringSent.emit(self.selected_stage)
        self.close()
"""
        from fire_control import FireControl
        self.close()
        self.window = FireControl(self.selected_stage) 
        self.window.show()
"""