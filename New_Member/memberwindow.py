import sys
from PyQt6.QtWidgets import QApplication, QLabel, QWidget, QPushButton, QMainWindow, QLineEdit, QVBoxLayout
sys.path.append('C:\\Users\\sidak\\Desktop\\Coding\\Monash Hackathon')
from Main_Stuff.ledger import addindividual


class membership(QWidget):

   def back_press(self):
      from Main_Stuff.options import opswindow
      self.close()
      self.new = opswindow()
      self.new.show()



   def __init__(self, name_data):
      super().__init__()

      self.setWindowTitle("Add new Member")
      self.setGeometry(600,300,300,100)
      self.setStyleSheet("background-color: #595b66;")


      returnmsg = QLabel("<h1>Action Complete! </h1>", parent = self)
      returnmsg.adjustSize()
      returnmsg.move((self.width()-returnmsg.width())//2,15)

      namemsg = QLabel("<h3>" + name_data + "</h3>", parent = self)
      namemsg.adjustSize()
      namemsg.move((self.width()-namemsg.width())//2,53)
 
      
      datamsg = QLabel(name_data + ' is now a member!', parent = self)
      datamsg.adjustSize()
      datamsg.move((self.width()-datamsg.width())//2,75)
      
      data = addindividual(name_data)

      print(data[0],data[1])
      
      Back = QPushButton("Back", self)
      Back.move(0,0)
      Back.clicked.connect(self.back_press) 
      self.show()


