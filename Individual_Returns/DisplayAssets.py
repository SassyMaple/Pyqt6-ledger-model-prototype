import sys
from PyQt6.QtWidgets import QApplication, QLabel, QWidget, QPushButton, QMainWindow, QLineEdit, QVBoxLayout
sys.path.append('C:\\Users\\sidak\\Desktop\\Coding\\Monash Hackathon')
from Main_Stuff.ledger import expected_returns

class Display(QWidget):

   def back_press(self):
      from Main_Stuff.options import opswindow
      self.close()
      self.new = opswindow()
      self.new.show()

   def __init__(self, name_data):
      super().__init__()
      self.setWindowTitle("Individual Liabilities")
      self.setGeometry(600,300,500,200)
      self.setStyleSheet("background-color: #595b66;")


      returnmsg = QLabel("<h1>Liabilities:</h1>", parent = self)
      returnmsg.adjustSize()
      returnmsg.move((self.width()-returnmsg.width())//2,15)

      namemsg = QLabel("<h3>" + name_data + "</h3>", parent = self)
      namemsg.adjustSize()
      namemsg.move((self.width()-namemsg.width())//2,50)
 

        
      data = expected_returns(name_data)
         #with bigger datasets can become memory intensive
      info = ''
      for i in data[1]:
         for j in range(3):
            if j == 0:
               info = info + '<b>Transaction ID: </b>'
            if j == 1:
               info = info + '<b>Payee: </b>'
            if j == 2:
               info = info + '<b>Amount: </b>'
            info = info + str(i[j]) + '&nbsp;' * 5
         info = info + '<br>'

      
      datamsg = QLabel(info, parent = self)
      datamsg.adjustSize()
      datamsg.move((self.width()-datamsg.width())//2,80)

      Back = QPushButton("Back", self)
      Back.move(0,0)
      Back.clicked.connect(self.back_press)         
      
      print(data)
      self.show()
        # QVBoxlayout only on a widget not a window?
