import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from PyQt5 import QtCore, QtGui, QtWidgets, uic
from fire_control import FireControl

def main():

    app = QtWidgets.QApplication(sys.argv)
    window = FireControl()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()