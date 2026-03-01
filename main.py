from PyQt6.QtWidgets import QApplication
from MainWindow import MainWindow
import subprocess
import sys
import os

def main():

    app = QApplication([])
    window = MainWindow()
    window.show()

    app.exec()

if __name__ == "__main__":
    main()