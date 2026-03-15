import sys
from PyQt6.QtWidgets import QApplication, QLabel, QPushButton, QMainWindow, QLineEdit, QWidget
sys.path.append('C:\\Users\\sidak\\Desktop\\Coding\\Monash Hackathon')
from Individual_Liabilities.DisplayLiabilities import Display



class payswin(QMainWindow):

    def back_press(self):
        from Main_Stuff.options import opswindow
        self.close()
        self.new = opswindow()
        self.new.show()

    def enter_press(self):
        print("hi")
        self.Name_data = self.name.text()  

    def button_press(self):
        print('hi')
        self.close()
        self.new = Display(self.Name_data)
        self.new.show()



    def __init__(self):
        super().__init__()
        self.setWindowTitle("Individual Liabilities")
        self.setGeometry(600,300,500,200)
        self.setStyleSheet("background-color: #595b66;")

        returnmsg = QLabel("<h1>Individual Liabilities:</h1>", parent = self)
        returnmsg.adjustSize()
        returnmsg.move((self.width()-returnmsg.width())//2,15)

        self.name = QLineEdit(self)
        self.name.move(200,80)
        self.name.setPlaceholderText("Enter Name...")
        self.name.setStyleSheet("placeholder-text-color: #a1accf")
        self.name.returnPressed.connect(self.enter_press)

        Enter = QPushButton("Enter", self)
        Enter.move(200,120)
        Enter.clicked.connect(self.button_press)

        Back = QPushButton("Back", self)
        Back.move(0,0)
        Back.clicked.connect(self.back_press)

        self.show()
    

if __name__ == '__main__':

    app = QApplication(sys.argv)

    window = payswin()

    sys.exit(app.exec())