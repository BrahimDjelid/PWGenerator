from PySide6.QtGui import *
from PySide6.QtWidgets import *
from PySide6.QtCore import *

from PySide6.QtUiTools import loadUiType
from passgenerator import get_password
from database import add_to_database , getInfoFromDB

import time

from mainui import Ui_MainWindow as MainUI


#MainUI , _ = loadUiType("./mainui.ui")

class MainApp (QMainWindow, MainUI):
   def __init__(self):
      QMainWindow.__init__(self)
      self.setupUi(self)
      self.setWindowFlags(Qt.Window)  # Ensures window can be resized
      self.resize(530, 430)
      self.btn_gen.clicked.connect(self.generate_pass)
      self.submit.clicked.connect(self.add_to_dataBase)
      self.get_info.clicked.connect(self.getInfoFromDB)
   
   def add_to_dataBase(self):
       data = [self.web.text() , self.email.text() , self.password.text()]
       add_to_database(*data)
       
       time.sleep(0.5)
       self.web.setText("")
       self.email.setText("")
       self.password.setText("")
       
   def getInfoFromDB(self):
        data = getInfoFromDB(self.webInput.text())
        if self.webInput.text() == "":
            return 0
        
        self.emailInput.setText(data[1])
        self.passwordInput.setText(data[2])
       
   def generate_pass(self):
      self.password.setText(get_password())
      self.email.text()
        
def main():
    app = QApplication()
    win = MainApp()
    win.show()
    app.exec()


if "__main__" == __name__:
    main()