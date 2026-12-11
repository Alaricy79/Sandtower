# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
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
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QGroupBox,
    QHBoxLayout, QLabel, QLineEdit, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QSpacerItem,
    QStatusBar, QTabWidget, QTextBrowser, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1100, 900)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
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

        self.gridLayout.addWidget(self.tabWidget, 0, 0, 1, 1)

        self.horizontalLayout_input_actions = QHBoxLayout()
        self.horizontalLayout_input_actions.setObjectName(u"horizontalLayout_input_actions")
        self.horizontalSpacer_input_actions = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_input_actions.addItem(self.horizontalSpacer_input_actions)

        self.pb_fill_defaults = QPushButton(self.centralwidget)
        self.pb_fill_defaults.setObjectName(u"pb_fill_defaults")

        self.horizontalLayout_input_actions.addWidget(self.pb_fill_defaults)


        self.gridLayout.addLayout(self.horizontalLayout_input_actions, 1, 0, 1, 1)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.gb_database_connections = QGroupBox(self.centralwidget)
        self.gb_database_connections.setObjectName(u"gb_database_connections")
        self.gridLayout_2 = QGridLayout(self.gb_database_connections)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.pb_save_to_database = QPushButton(self.gb_database_connections)
        self.pb_save_to_database.setObjectName(u"pb_save_to_database")

        self.gridLayout_2.addWidget(self.pb_save_to_database, 5, 0, 1, 2)

        self.lb_selected_workshop = QLabel(self.gb_database_connections)
        self.lb_selected_workshop.setObjectName(u"lb_selected_workshop")

        self.gridLayout_2.addWidget(self.lb_selected_workshop, 2, 0, 1, 1)

        self.cb_crane_workshop = QComboBox(self.gb_database_connections)
        self.cb_crane_workshop.setObjectName(u"cb_crane_workshop")

        self.gridLayout_2.addWidget(self.cb_crane_workshop, 2, 1, 1, 1)

        self.pb_select_workshop = QPushButton(self.gb_database_connections)
        self.pb_select_workshop.setObjectName(u"pb_select_workshop")

        self.gridLayout_2.addWidget(self.pb_select_workshop, 2, 2, 1, 1)

        self.lb_this_crane_id = QLabel(self.gb_database_connections)
        self.lb_this_crane_id.setObjectName(u"lb_this_crane_id")

        self.gridLayout_2.addWidget(self.lb_this_crane_id, 3, 0, 1, 2)

        self.le_this_crane_name = QLineEdit(self.gb_database_connections)
        self.le_this_crane_name.setObjectName(u"le_this_crane_name")

        self.gridLayout_2.addWidget(self.le_this_crane_name, 4, 0, 1, 2)

        self.pb_create_new_crane = QPushButton(self.gb_database_connections)
        self.pb_create_new_crane.setObjectName(u"pb_create_new_crane")

        self.gridLayout_2.addWidget(self.pb_create_new_crane, 6, 0, 1, 2)

        self.pb_save_as_new_crane = QPushButton(self.gb_database_connections)
        self.pb_save_as_new_crane.setObjectName(u"pb_save_as_new_crane")

        self.gridLayout_2.addWidget(self.pb_save_as_new_crane, 7, 0, 1, 2)

        self.pb_open_database = QPushButton(self.gb_database_connections)
        self.pb_open_database.setObjectName(u"pb_open_database")

        self.gridLayout_2.addWidget(self.pb_open_database, 8, 0, 1, 2)

        self.pb_create_pdf = QPushButton(self.gb_database_connections)
        self.pb_create_pdf.setObjectName(u"pb_create_pdf")

        self.gridLayout_2.addWidget(self.pb_create_pdf, 9, 0, 1, 2)

        self.cb_customers_names = QComboBox(self.gb_database_connections)
        self.cb_customers_names.setObjectName(u"cb_customers_names")

        self.gridLayout_2.addWidget(self.cb_customers_names, 0, 1, 1, 1)

        self.pb_create_customer = QPushButton(self.gb_database_connections)
        self.pb_create_customer.setObjectName(u"pb_create_customer")

        self.gridLayout_2.addWidget(self.pb_create_customer, 0, 2, 1, 1)

        self.pb_open_customers = QPushButton(self.gb_database_connections)
        self.pb_open_customers.setObjectName(u"pb_open_customers")

        self.gridLayout_2.addWidget(self.pb_open_customers, 0, 3, 1, 1)

        self.cb_tender_id = QComboBox(self.gb_database_connections)
        self.cb_tender_id.setObjectName(u"cb_tender_id")

        self.gridLayout_2.addWidget(self.cb_tender_id, 1, 1, 1, 1)

        self.pb_create_tender = QPushButton(self.gb_database_connections)
        self.pb_create_tender.setObjectName(u"pb_create_tender")

        self.gridLayout_2.addWidget(self.pb_create_tender, 1, 2, 1, 1)

        self.lb_customer = QLabel(self.gb_database_connections)
        self.lb_customer.setObjectName(u"lb_customer")

        self.gridLayout_2.addWidget(self.lb_customer, 0, 0, 1, 1)

        self.lb_tender = QLabel(self.gb_database_connections)
        self.lb_tender.setObjectName(u"lb_tender")

        self.gridLayout_2.addWidget(self.lb_tender, 1, 0, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_2.addItem(self.verticalSpacer, 10, 0, 1, 1)


        self.horizontalLayout.addWidget(self.gb_database_connections)

        self.tb_input_summary = QTextBrowser(self.centralwidget)
        self.tb_input_summary.setObjectName(u"tb_input_summary")
        self.tb_input_summary.setMinimumSize(QSize(0, 180))

        self.horizontalLayout.addWidget(self.tb_input_summary)

        self.horizontalLayout.setStretch(0, 1)
        self.horizontalLayout.setStretch(1, 1)

        self.gridLayout.addLayout(self.horizontalLayout, 2, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1100, 21))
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
        self.gb_database_connections.setTitle(QCoreApplication.translate("MainWindow", u"\u0414\u0430\u043d\u043d\u044b\u0435", None))
        self.pb_save_to_database.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u0432 \u0431\u0430\u0437\u0443", None))
        self.lb_selected_workshop.setText(QCoreApplication.translate("MainWindow", u"\u0426\u0435\u0445", None))
        self.pb_select_workshop.setText(QCoreApplication.translate("MainWindow", u"\u0426\u0435\u0445\u0438", None))
        self.lb_this_crane_id.setText(QCoreApplication.translate("MainWindow", u"ID \u043a\u0440\u0430\u043d\u0430: \u0435\u0449\u0451 \u043d\u0435 \u0441\u043e\u0445\u0440\u0430\u043d\u0451\u043d", None))
        self.le_this_crane_name.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435 \u043a\u0440\u0430\u043d\u0430", None))
        self.pb_create_new_crane.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u043d\u043e\u0432\u044b\u0439 \u043a\u0440\u0430\u043d", None))
        self.pb_save_as_new_crane.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u043a\u0430\u043a \u043d\u043e\u0432\u044b\u0439 \u043a\u0440\u0430\u043d", None))
        self.pb_open_database.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043a\u0440\u044b\u0442\u044c \u0431\u0430\u0437\u0443 \u043a\u0440\u0430\u043d\u043e\u0432", None))
        self.pb_create_pdf.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c PDF", None))
        self.pb_create_customer.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u0437\u0430\u043a\u0430\u0437\u0447\u0438\u043a\u0430", None))
        self.pb_open_customers.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0430\u043a\u0430\u0437\u0447\u0438\u043a\u0438", None))
        self.pb_create_tender.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u0442\u0435\u043d\u0434\u0435\u0440", None))
        self.lb_customer.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0430\u043a\u0430\u0437\u0447\u0438\u043a", None))
        self.lb_tender.setText(QCoreApplication.translate("MainWindow", u"\u0422\u0435\u043d\u0434\u0435\u0440", None))
    # retranslateUi

