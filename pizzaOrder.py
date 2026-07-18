import os
os.system("cls")

import sys
from PyQt5 import QtCore,QtWidgets
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication,QGridLayout,QWidget,QScrollArea,QFrame
from PyQt5.QtWidgets import QLabel,QPushButton,QLineEdit,QComboBox,QTextEdit
from PyQt5.QtWidgets import QCheckBox,QMessageBox
from PyQt5.QtGui import QPixmap,QIcon,QFont,QTextOption

class MainWindow(QWidget):
    def makeLabel(self,caption,x,y,w,h,mode,pictfile):
        temp = QLabel(caption,self)
        temp.setGeometry(x,y,w,h)
        if mode == 1:
            font = QFont("Verdana",20,False)
            font.setBold(True)
            temp.setFont(font)
            temp.setAlignment(Qt.AlignCenter)
        elif mode == 2:
            font = QFont("Courier New",14,False)
            font.setBold(True)
            temp.setFont(font)
        elif mode == 3:
            font = QFont("Courier New",10,False)
            font.setBold(True)
            temp.setFont(font)
        elif mode == 4:
            temp.setStyleSheet("background:white;")
            temp.setPixmap(QPixmap(pictfile))
            temp.setScaledContents(True)
        temp.setParent(self.mainFrame)
        return temp
    def makeCheckBox(self,x,y,w,h):
        temp = QCheckBox()
        temp.setParent(self.mainFrame)
        temp.setGeometry(x,y,w,h)
        temp.setParent(self.mainFrame)
        return temp
    def makeLineEdit(self,x,y,w,h):
        font = QFont("Courier New",16,False)
        font.setBold(True)
        temp = QLineEdit(self)
        temp.setFont(font)
        temp.setAlignment(QtCore.Qt.AlignCenter)
        temp.setGeometry(x,y,w,h)
        temp.setStyleSheet("border:2px solid black;background:white;")
        temp.setParent(self.mainFrame)
        return temp
    def makeComboBox(self,x,y,w,h,items):
        font = QFont("Courier New",12,False)
        font.setBold(True)
        temp = QComboBox(self)
        temp.addItems(items)
        temp.setFont(font)
        temp.setCurrentIndex(0)
        temp.setGeometry(x,y,w,h)
        temp.setStyleSheet("border:2px solid black;background:white;")
        temp.setParent(self.mainFrame)
        return temp
    def makeTextEdit(self,x,y,w,h):
        font = QFont("Courier New",16,False)
        font.setBold(True)
        temp = QTextEdit(self)
        temp.setFont(font)
        temp.setAlignment(QtCore.Qt.AlignLeft)
        temp.setGeometry(x,y,w,h)
        temp.setStyleSheet("border:2px solid black;background:white;")
        temp.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOn)
        temp.setWordWrapMode(QTextOption.NoWrap)
        temp.setParent(self.mainFrame)
        return temp
    def makePushButton(self,caption,x,y,w,h):
        font = QFont("Courier New",16,False)
        font.setBold(True)
        temp = QPushButton(caption,self)
        temp.setFont(font)
        temp.setGeometry(x,y,w,h)
        temp.setStyleSheet("background:silver;")
        temp.setParent(self.mainFrame)
        return temp
    def drawLine(self,x,y,w,h):
        line = QtWidgets.QFrame(self.mainFrame)
        line.setGeometry(QtCore.QRect(x,y,w,h))
        line.setFrameShape(QtWidgets.QFrame.HLine)
        return None
    def priceChange(self):
        source = self.sender()
        if source == self.cmbxSize[0]:
            self.lblPrice[0].setText("Rs.{:.2f}".format(self.price[0][self.cmbxSize[0].currentIndex()]))
        elif source == self.cmbxSize[1]:
            self.lblPrice[1].setText("Rs.{:.2f}".format(self.price[1][self.cmbxSize[1].currentIndex()]))
        elif source == self.cmbxSize[2]:
            self.lblPrice[2].setText("Rs.{:.2f}".format(self.price[2][self.cmbxSize[2].currentIndex()]))
        elif source == self.cmbxSize[3]:
            self.lblPrice[3].setText("Rs.{:.2f}".format(self.price[3][self.cmbxSize[3].currentIndex()]))
        self.billGenerate()
        return None
    def billGenerate(self):
        total = 0
        self.lblTotal.setText(str(total))
        for idx in range(len(self.chkboxType)):
            if self.chkboxType[idx].isChecked():
                if idx<4:
                    total += int(self.cmbxQty[idx].currentText())*self.price[idx][int(self.cmbxSize[idx].currentIndex())]
                else:
                    total += int(self.cmbxQty[idx].currentText())*self.price[idx]
        self.lblTotal.setText("Rs.{:.2f}".format(total))
        return None
    def recordData(self):
        QMessageBox.about(None,"Insert Confirm","Record Inserted Successfully")
        return None
    def appExit(self):
        exit(0)
        return None
    def __init__(self):
        super().__init__()
        formLayout = QGridLayout()
        formWidget = QWidget()
        formWidget.setLayout(formLayout)
        scrollArea = QScrollArea()
        scrollArea.setWidget(formWidget)
        self.mainFrame = QFrame()
        self.mainFrame.setStyleSheet('background:white;')
        self.mainFrame.setMinimumSize(460,1370)
        scrollArea.setWidget(self.mainFrame)
        mainLayout = QGridLayout()
        mainLayout.addWidget(scrollArea)
        self.setLayout(mainLayout)

        self.lblMainPict = self.makeLabel("",0,0,460,150,4,os.path.dirname(__file__)+os.sep+"01.jpg")
        self.makeLabel("Pizza Order Form",55,150,350,40,1,"")
        self.makeLabel("Menu",20,190,50,30,2,"")
        self.drawLine(0,220,460,5)

        self.price = [[350,400,425],[325,375,400],[310,350,375],[300,340,370],60,60]
        self.qty = ["1","2","3","4","5","6","7","8","9","10"]
        self.size = ["Small","Medium","Large"]
        self.extra = ["None","Extra Ice"]
        self.options = ["Normal","Pink"]

        self.chkboxType = []
        self.lblPrice = []
        self.cmbxQty = []
        self.cmbxSize = []

        self.chkboxType.append(self.makeCheckBox(10,270,20,30))
        self.makeLabel("",30,230,100,100,4,os.path.dirname(__file__)+os.sep+"02.jpg")
        self.makeLabel("Pizza Neopolitan",130,230,200,30,2,"")
        self.lblPrice.append(self.makeLabel("Rs.{:.2f}".format(self.price[0][0]),350,230,100,30,2,""))
        self.makeLabel("Ingredients will be written here",130,260,260,30,3,"")
        self.makeLabel("Quantity",130,290,70,30,3,"")
        self.cmbxQty.append(self.makeComboBox(200,290,70,30,self.qty))
        self.makeLabel("Size",280,290,70,30,3,"")
        self.cmbxSize.append(self.makeComboBox(320,290,100,30,self.size))
        self.cmbxSize[0].currentIndexChanged.connect(self.priceChange)
        self.drawLine(0,330,460,5)

        self.chkboxType.append(self.makeCheckBox(10,380,20,30))
        self.makeLabel("",30,340,100,100,4,os.path.dirname(__file__)+os.sep+"03.jpg")
        self.makeLabel("Pizza Pepperoni",130,340,200,30,2,"")
        self.lblPrice.append(self.makeLabel("Rs.{:.2f}".format(self.price[1][0]),350,340,100,30,2,""))
        self.makeLabel("Ingredients will be written here",130,370,260,30,3,"")
        self.makeLabel("Quantity",130,400,70,30,3,"")
        self.cmbxQty.append(self.makeComboBox(200,400,70,30,self.qty))
        self.makeLabel("Size",280,400,70,30,3,"")
        self.cmbxSize.append(self.makeComboBox(320,400,100,30,self.size))
        self.cmbxSize[1].currentIndexChanged.connect(self.priceChange)
        self.drawLine(0,440,460,5)

        self.chkboxType.append(self.makeCheckBox(10,490,20,30))
        self.makeLabel("",30,450,100,100,4,os.path.dirname(__file__)+os.sep+"04.jpg")
        self.makeLabel("Pizza Mare e Monti",130,450,200,30,2,"")
        self.lblPrice.append(self.makeLabel("Rs.{:.2f}".format(self.price[2][0]),350,450,100,30,2,""))
        self.makeLabel("Ingredients will be written here",130,480,260,30,3,"")
        self.makeLabel("Quantity",130,510,70,30,3,"")
        self.cmbxQty.append(self.makeComboBox(200,510,70,30,self.qty))
        self.makeLabel("Size",280,510,70,30,3,"")
        self.cmbxSize.append(self.makeComboBox(320,510,100,30,self.size))
        self.cmbxSize[2].currentIndexChanged.connect(self.priceChange)
        self.drawLine(0,550,460,5)

        self.chkboxType.append(self.makeCheckBox(10,600,20,30))
        self.makeLabel("",30,560,100,100,4,os.path.dirname(__file__)+os.sep+"05.jpg")
        self.makeLabel("Pizza Supreme",130,560,200,30,2,"")
        self.lblPrice.append(self.makeLabel("Rs.{:.2f}".format(self.price[3][0]),350,560,100,30,2,""))
        self.makeLabel("Ingredients will be written here",130,590,260,30,3,"")
        self.makeLabel("Quantity",130,620,70,30,3,"")
        self.cmbxQty.append(self.makeComboBox(200,620,70,30,self.qty))
        self.makeLabel("Size",280,620,70,30,3,"")
        self.cmbxSize.append(self.makeComboBox(320,620,100,30,self.size))
        self.cmbxSize[3].currentIndexChanged.connect(self.priceChange)
        self.drawLine(0,660,460,5)

        self.chkboxType.append(self.makeCheckBox(10,710,20,30))
        self.makeLabel("",30,670,100,100,4,os.path.dirname(__file__)+os.sep+"06.jpg")
        self.makeLabel("Orange Juice",130,670,200,30,2,"")
        self.lblPrice.append(self.makeLabel("Rs.{:.2f}".format(self.price[4]),350,670,100,30,2,""))
        self.makeLabel("Ingredients will be written here",130,700,260,30,3,"")
        self.makeLabel("Quantity",130,730,70,30,3,"")
        self.cmbxQty.append(self.makeComboBox(200,730,70,30,self.qty))
        self.makeLabel("Size",280,730,70,30,3,"")
        self.cmbxSize.append(self.makeComboBox(320,730,100,30,self.extra))
        self.drawLine(0,770,460,5)

        self.chkboxType.append(self.makeCheckBox(10,820,20,30))
        self.makeLabel("",30,780,100,100,4,os.path.dirname(__file__)+os.sep+"07.jpg")
        self.makeLabel("Orange Juice",130,780,200,30,2,"")
        self.lblPrice.append(self.makeLabel("Rs.{:.2f}".format(self.price[5]),350,780,100,30,2,""))
        self.makeLabel("Ingredients will be written here",130,810,260,30,3,"")
        self.makeLabel("Quantity",130,840,70,30,3,"")
        self.cmbxQty.append(self.makeComboBox(200,840,70,30,self.qty))
        self.makeLabel("Size",280,840,70,30,3,"")
        self.cmbxSize.append(self.makeComboBox(320,840,100,30,self.options))
        self.drawLine(0,880,460,5)

        self.makeLabel("Total",260,890,70,30,2,"")
        self.lblTotal = self.makeLabel("Rs. 0.00",330,890,150,30,2,"")

        self.makeLabel("Name",10,930,70,30,2,"")
        self.FName = self.makeLineEdit(10,960,200,30)
        self.LName = self.makeLineEdit(250,960,200,30)
        self.makeLabel("FName",10,990,70,30,3,"")
        self.makeLabel("LName",250,990,70,30,3,"")
        self.makeLabel("EMail",10,1020,70,30,2,"")
        self.EMail = self.makeLineEdit(10,1050,200,30)
        self.makeLabel("Phone",250,1020,70,30,2,"")
        self.Phone = self.makeLineEdit(250,1050,200,30)
        self.makeLabel("example@example.com",10,1080,170,30,3,"")
        self.makeLabel("Pickup Date",10,1110,150,30,2,"")
        self.pickupDate = self.makeLineEdit(10,1140,200,30)
        self.pickupDate.setPlaceholderText("dd-mm-yyyy")
        self.makeLabel("Pickup Time",250,1110,150,30,2,"")
        self.pickupTime = self.makeLineEdit(250,1140,100,30)
        self.pickupTime.setPlaceholderText("HH:MM")
        self.amPM = self.makeComboBox(360,1140,90,30,["AM","PM"])
        self.makeLabel("Additional Notes",10,1180,200,30,2,"")
        self.addlNote = self.makeTextEdit(10,1210,440,100)

        self.btnSubmit = self.makePushButton("Submit",86,1320,100,30)
        self.btnSubmit.clicked.connect(self.recordData)
        self.btnExit = self.makePushButton("Exit",272,1320,100,30)
        self.btnExit.clicked.connect(self.appExit)

        pass
    pass

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.setWindowTitle("Pizza Order Form")
    window.setWindowIcon(QIcon(os.path.dirname(__file__)+os.sep+'icon.jpg'))
    window.setFixedSize(505,650)
    window.move(400,20)
    window.show()
    sys.exit(app.exec_())
