#start

import sys
from PyQt6.QtWidgets import QApplication, QLabel, QWidget, QPushButton, QMainWindow
from options import opswindow

class StartingWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Friend Ledger")
        self.setGeometry(600,400,300,150)
        welcomemsg = QLabel("<h1>Welcome:</h1>", parent = self)
        welcomemsg.move((self.width()-welcomemsg.width())//2,15)
        welcomemsg.adjustSize()
        start_button = QPushButton("Start", self)
        start_button.move((self.width()-start_button.width())//2,80)
        start_button.clicked.connect(self.start_pressed)
        self.setStyleSheet("background-color: #595b66")
        #line below is the one for the background image which looks weird
        #self.setStyleSheet("background-image: url(C:/Users/sidak/Desktop/grad.jpg); background-repeat: no-repeat; background-position: center")
        self.show()

    def start_pressed(self):
        self.options = opswindow()
        self.options.show()
        self.close()
    

if __name__ == '__main__':

    app = QApplication(sys.argv)

    window = StartingWindow()

    sys.exit(app.exec())