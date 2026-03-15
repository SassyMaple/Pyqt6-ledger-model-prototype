#options

import sys
from PyQt6.QtWidgets import QApplication, QLabel, QWidget, QGridLayout, QPushButton, QVBoxLayout
sys.path.append('C:\\Users\\sidak\\Desktop\\Coding\\Monash Hackathon')
from Individual_Liabilities.Liabilities import payswin
from Individual_Returns.frontwindow import Returnswin
from New_Member.addperson import newaccount
from New_Trans.Trans import newtrans
from Payment_Made.payment import Payment

class opswindow(QWidget):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Options Menu")
        self.setGeometry(400,400,1000,200)
        msg = QLabel("<h1>What Would You Like To Do?</h1>", parent = self)
        msg.adjustSize()
        msg.move(335,15)

        layout = QGridLayout()

        self.setStyleSheet("background-color: #595b66;")

        self.T = QPushButton("New Transaction")

        self.P = QPushButton("Log Payment")

        self.L = QPushButton("Individual Liabilities")

        self.R = QPushButton("Individual Returns")
        
        self.E = QPushButton("Personal History")
        
        self.I = QPushButton("Add Individual Profile")

        Buttons = [self.T, self.P, self.L, self.R, self.E, self.I]

        for i in range(len(Buttons)):
            if i < 3:
                layout.addWidget(Buttons[i], 0, i+1)
            else:
                layout.addWidget(Buttons[i], 1, i-2)
            Buttons[i].clicked.connect(self.button_activated)

        self.setLayout(layout)
        self.show()

    def button_activated(self):
        button = self.sender()
        if button == self.T:
            self.new = newtrans()
            self.new.show()
            self.close()
        elif button == self.R:
            self.new = Returnswin()
            self.new.show()
            self.close()
        elif button == self.P:
            self.new = Payment()
            self.new.show()
            self.close()
        elif button == self.L:
            self.new = payswin()
            self.new.show()
            self.close()
        elif button == self.I:
            self.new = newaccount()
            self.new.show()
            self.close()

