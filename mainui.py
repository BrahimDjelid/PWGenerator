# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainui.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)
import src_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(526, 352)
        icon = QIcon()
        icon.addFile(u":/img/imgs/password.ico", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        MainWindow.setWindowIcon(icon)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setSpacing(0)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.container = QFrame(self.centralwidget)
        self.container.setObjectName(u"container")
        self.container.setStyleSheet(u"background-color: rgb(2, 16, 21);")
        self.container.setFrameShape(QFrame.StyledPanel)
        self.container.setFrameShadow(QFrame.Raised)
        self.verticalLayout = QVBoxLayout(self.container)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.header = QFrame(self.container)
        self.header.setObjectName(u"header")
        self.header.setStyleSheet(u"")
        self.header.setFrameShape(QFrame.StyledPanel)
        self.header.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.header)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.widget = QWidget(self.header)
        self.widget.setObjectName(u"widget")
        font = QFont()
        font.setPointSize(8)
        self.widget.setFont(font)
        self.widget.setStyleSheet(u"image: url(:/img/imgs/website.png);")

        self.verticalLayout_2.addWidget(self.widget)

        self.label = QLabel(self.header)
        self.label.setObjectName(u"label")
        font1 = QFont()
        font1.setPointSize(13)
        self.label.setFont(font1)
        self.label.setStyleSheet(u"color: rgb(255, 255, 255)")
        self.label.setAlignment(Qt.AlignCenter)

        self.verticalLayout_2.addWidget(self.label)


        self.verticalLayout.addWidget(self.header)

        self.body = QFrame(self.container)
        self.body.setObjectName(u"body")
        self.body.setStyleSheet(u"")
        self.body.setFrameShape(QFrame.StyledPanel)
        self.body.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.body)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.frame = QFrame(self.body)
        self.frame.setObjectName(u"frame")
        self.frame.setStyleSheet(u"")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.web = QLineEdit(self.frame)
        self.web.setObjectName(u"web")
        font2 = QFont()
        font2.setPointSize(12)
        self.web.setFont(font2)
        self.web.setStyleSheet(u"color: #fff;\n"
"padding: 5px;\n"
"border: 2px solid orange;")

        self.verticalLayout_3.addWidget(self.web)

        self.email = QLineEdit(self.frame)
        self.email.setObjectName(u"email")
        self.email.setFont(font2)
        self.email.setStyleSheet(u"color: #fff;\n"
"padding: 5px;\n"
"border: 2px solid orange;")

        self.verticalLayout_3.addWidget(self.email)

        self.password = QLineEdit(self.frame)
        self.password.setObjectName(u"password")
        self.password.setFont(font2)
        self.password.setStyleSheet(u"color: #fff;\n"
"padding: 5px;\n"
"border: 2px solid orange;")

        self.verticalLayout_3.addWidget(self.password)

        self.btn_gen = QPushButton(self.frame)
        self.btn_gen.setObjectName(u"btn_gen")
        font3 = QFont()
        font3.setPointSize(10)
        self.btn_gen.setFont(font3)
        self.btn_gen.setStyleSheet(u"color: #fff;\n"
"background-color: rgb(253,116,109);\n"
"padding: 10px 12px;")
        self.btn_gen.setFlat(False)

        self.verticalLayout_3.addWidget(self.btn_gen)

        self.submit = QPushButton(self.frame)
        self.submit.setObjectName(u"submit")
        self.submit.setFont(font3)
        self.submit.setStyleSheet(u"color: #fff;\n"
"background-color: rgb(187, 187, 8);\n"
"padding: 10px 12px;")
        self.submit.setFlat(False)

        self.verticalLayout_3.addWidget(self.submit)


        self.horizontalLayout.addWidget(self.frame)

        self.frame_2 = QFrame(self.body)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setStyleSheet(u"")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame_2)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.webInput = QLineEdit(self.frame_2)
        self.webInput.setObjectName(u"webInput")
        self.webInput.setFont(font2)
        self.webInput.setStyleSheet(u"color: #fff;\n"
"padding: 5px;\n"
"border: 2px solid orange;")

        self.verticalLayout_4.addWidget(self.webInput)

        self.get_info = QPushButton(self.frame_2)
        self.get_info.setObjectName(u"get_info")
        self.get_info.setFont(font3)
        self.get_info.setStyleSheet(u"color: #fff;\n"
"background-color: rgb(253,116,109);\n"
"padding: 10px 12px;")

        self.verticalLayout_4.addWidget(self.get_info)

        self.emailInput = QLineEdit(self.frame_2)
        self.emailInput.setObjectName(u"emailInput")
        self.emailInput.setFont(font2)
        self.emailInput.setStyleSheet(u"color: #fff;\n"
"padding: 5px;\n"
"border: 2px solid orange;")

        self.verticalLayout_4.addWidget(self.emailInput)

        self.passwordInput = QLineEdit(self.frame_2)
        self.passwordInput.setObjectName(u"passwordInput")
        self.passwordInput.setFont(font2)
        self.passwordInput.setStyleSheet(u"color: #fff;\n"
"padding: 5px;\n"
"border: 2px solid orange;")

        self.verticalLayout_4.addWidget(self.passwordInput)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_4.addItem(self.verticalSpacer)


        self.horizontalLayout.addWidget(self.frame_2)


        self.verticalLayout.addWidget(self.body)


        self.gridLayout.addWidget(self.container, 0, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"pswdGenerator", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Password Generator", None))
        self.web.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Web....", None))
        self.email.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Email", None))
        self.password.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Password", None))
        self.btn_gen.setText(QCoreApplication.translate("MainWindow", u"Generate Password", None))
        self.submit.setText(QCoreApplication.translate("MainWindow", u"Submit", None))
        self.webInput.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Web....", None))
        self.get_info.setText(QCoreApplication.translate("MainWindow", u"Get Info", None))
        self.emailInput.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Email", None))
        self.passwordInput.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Password", None))
    # retranslateUi

