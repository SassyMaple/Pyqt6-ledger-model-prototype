import sys
from PyQt6.QtWidgets import QApplication, QLabel, QWidget, QPushButton, QMainWindow, QLineEdit, QVBoxLayout
sys.path.append('C:\\Users\\sidak\\Desktop\\Coding\\Monash Hackathon')
from Main_Stuff.ledger import addamountowing


class newtrans(QWidget):

    def back_press(self):
        from Main_Stuff.options import opswindow
        self.close()
        self.new = opswindow()
        self.new.show()

    def p_enter_press(self):
        self.pinfo = self.payee.text()

    def l_enter_press(self):
        self.linfo = self.lender.text()

    def a_enter_press(self):
        self.ainfo = int(self.amount.text())

    def t_enter_press(self):
        self.tinfo = int(self.transid.text())
    

    def confirm_button_press(self):
        data = addamountowing(self.tinfo, self.linfo, self.ainfo, self.pinfo)
        print(data)
        print('hi')

    def again_button_press(self):
        self.close()
        self.new = newtrans()
        self.new.show()
        

    def __init__(self):
        super().__init__()
        self.setWindowTitle("New Transaction")
        self.setGeometry(600,300,400,300)
        self.setStyleSheet("background-color: #595b66;")

        transmsg = QLabel("<h1>New Transaction:</h1>", parent = self)
        transmsg.adjustSize()
        transmsg.move((self.width()-transmsg.width())//2,15)


        layout = QVBoxLayout()
        layout.setSpacing(10)
        layout.setContentsMargins(100,50,100,50)

        self.payee = QLineEdit(self)
        self.payee.setPlaceholderText("Who is the payee?")
        self.payee.setStyleSheet("placeholder-text-color: #a1accf")
        self.payee.returnPressed.connect(self.p_enter_press)
        layout.addWidget(self.payee)

        self.lender = QLineEdit(self)
        self.lender.setPlaceholderText("Who is the lender?")
        self.lender.setStyleSheet("placeholder-text-color: #a1accf")
        self.lender.returnPressed.connect(self.l_enter_press)
        layout.addWidget(self.lender)

        self.amount = QLineEdit(self)
        self.amount.setPlaceholderText("What is the amount?")
        self.amount.setStyleSheet("placeholder-text-color: #a1accf")
        self.amount.returnPressed.connect(self.a_enter_press)
        layout.addWidget(self.amount)

        self.transid = QLineEdit(self)
        self.transid.setPlaceholderText("What is the transaction ID?")
        self.transid.setStyleSheet("placeholder-text-color: #a1accf")
        self.transid.returnPressed.connect(self.t_enter_press)   #when pressing enter, does everything get updated
        layout.addWidget(self.transid)


        Again = QPushButton("Add another payment?", self)
        Again.adjustSize()
        Again.move((self.width()-Again.width())//2,260)
        Again.clicked.connect(self.again_button_press)
        self.setLayout(layout)

        confirm = QPushButton("Confirm", self)
        confirm.adjustSize()
        confirm.move((100-confirm.width())//2+300,209)
        confirm.clicked.connect(self.confirm_button_press)

        Back = QPushButton("Back", self)
        Back.move(0,0)
        Back.clicked.connect(self.back_press)

        self.show()



if __name__ == '__main__':

    app = QApplication(sys.argv)

    window = newtrans()

    sys.exit(app.exec())