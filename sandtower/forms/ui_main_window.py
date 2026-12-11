# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QMainWindow, QMenuBar,
    QPushButton, QSizePolicy, QSpacerItem, QStatusBar,
    QTabWidget, QTextBrowser, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1100, 900)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_main = QVBoxLayout(self.centralwidget)
        self.verticalLayout_main.setObjectName(u"verticalLayout_main")
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tab_shop_environment = QWidget()
        self.tab_shop_environment.setObjectName(u"tab_shop_environment")
        self.verticalLayout_shop_environment = QVBoxLayout(self.tab_shop_environment)
        self.verticalLayout_shop_environment.setObjectName(u"verticalLayout_shop_environment")
        self.tabWidget.addTab(self.tab_shop_environment, "")
        self.tab_crane_parameters = QWidget()
        self.tab_crane_parameters.setObjectName(u"tab_crane_parameters")
        self.verticalLayout_crane_parameters = QVBoxLayout(self.tab_crane_parameters)
        self.verticalLayout_crane_parameters.setObjectName(u"verticalLayout_crane_parameters")
        self.tabWidget.addTab(self.tab_crane_parameters, "")
        self.tab_additional_parameters = QWidget()
        self.tab_additional_parameters.setObjectName(u"tab_additional_parameters")
        self.verticalLayout_additional_parameters = QVBoxLayout(self.tab_additional_parameters)
        self.verticalLayout_additional_parameters.setObjectName(u"verticalLayout_additional_parameters")
        self.tabWidget.addTab(self.tab_additional_parameters, "")
        self.tab_crane_standards = QWidget()
        self.tab_crane_standards.setObjectName(u"tab_crane_standards")
        self.verticalLayout_crane_standards = QVBoxLayout(self.tab_crane_standards)
        self.verticalLayout_crane_standards.setObjectName(u"verticalLayout_crane_standards")
        self.tabWidget.addTab(self.tab_crane_standards, "")

        self.verticalLayout_main.addWidget(self.tabWidget)

        self.horizontalLayout_input_actions = QHBoxLayout()
        self.horizontalLayout_input_actions.setObjectName(u"horizontalLayout_input_actions")
        self.horizontalSpacer_input_actions = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_input_actions.addItem(self.horizontalSpacer_input_actions)

        self.pb_fill_defaults = QPushButton(self.centralwidget)
        self.pb_fill_defaults.setObjectName(u"pb_fill_defaults")

        self.horizontalLayout_input_actions.addWidget(self.pb_fill_defaults)

        self.pb_save_inputs = QPushButton(self.centralwidget)
        self.pb_save_inputs.setObjectName(u"pb_save_inputs")

        self.horizontalLayout_input_actions.addWidget(self.pb_save_inputs)


        self.verticalLayout_main.addLayout(self.horizontalLayout_input_actions)

        self.tb_input_summary = QTextBrowser(self.centralwidget)
        self.tb_input_summary.setObjectName(u"tb_input_summary")
        self.tb_input_summary.setMinimumSize(QSize(0, 180))

        self.verticalLayout_main.addWidget(self.tb_input_summary)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1100, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Sandtower \u2014 \u043f\u0440\u043e\u0435\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435 \u043a\u0440\u0430\u043d\u0430", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_shop_environment), QCoreApplication.translate("MainWindow", u"\u0423\u0441\u043b\u043e\u0432\u0438\u044f \u044d\u043a\u0441\u043f\u043b\u0443\u0430\u0442\u0430\u0446\u0438\u0438", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_crane_parameters), QCoreApplication.translate("MainWindow", u"\u041e\u0441\u043d\u043e\u0432\u043d\u044b\u0435 \u043f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b \u043a\u0440\u0430\u043d\u0430", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_additional_parameters), QCoreApplication.translate("MainWindow", u"\u041f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b \u043a\u043e\u043c\u043f\u043e\u043d\u0435\u043d\u0442\u043e\u0432 \u043a\u0440\u0430\u043d\u0430", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_crane_standards), QCoreApplication.translate("MainWindow", u"\u0421\u0442\u0430\u043d\u0434\u0430\u0440\u0442\u044b \u043a\u043e\u043c\u043f\u043e\u043d\u0435\u043d\u0442\u043e\u0432 \u043a\u0440\u0430\u043d\u0430", None))
        self.pb_fill_defaults.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0430\u043f\u043e\u043b\u043d\u0438\u0442\u044c \u0432\u0441\u0435 \u0443\u043c\u043e\u043b\u0447\u0430\u043d\u0438\u044f", None))
        self.pb_save_inputs.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
    # retranslateUi

