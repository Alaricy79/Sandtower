# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'information_connections_form.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QGroupBox, QPushButton,
    QSizePolicy, QTabWidget, QVBoxLayout, QWidget)

class Ui_f_information_connections(object):
    def setupUi(self, f_information_connections):
        if not f_information_connections.objectName():
            f_information_connections.setObjectName(u"f_information_connections")
        f_information_connections.resize(400, 200)
        self.gridLayout = QGridLayout(f_information_connections)
        self.gridLayout.setObjectName(u"gridLayout")
        self.t_information_connections = QTabWidget(f_information_connections)
        self.t_information_connections.setObjectName(u"t_information_connections")
        self.t_information_connections.setStyleSheet(u"/* 1. \u0424\u043e\u043d \u0441\u0430\u043c\u0438\u0445 \u0441\u0442\u0440\u0430\u043d\u0438\u0446 */\n"
"QWidget#t_real {\n"
"    background-color: #E8F5E9;\n"
"}\n"
"QWidget#t_legal {\n"
"    background-color: #F1F5F9;\n"
"}\n"
"QWidget#t_management {\n"
"    background-color: #E3F2FD;\n"
"}\n"
"\n"
"/* 2. \u0411\u0430\u0437\u043e\u0432\u0430\u044f \u0433\u0435\u043e\u043c\u0435\u0442\u0440\u0438\u044f \u00ab\u0443\u0448\u0435\u043a\u00bb \u0432\u043a\u043b\u0430\u0434\u043e\u043a */\n"
"QTabBar::tab {\n"
"    padding: 6px 14px;\n"
"    border: 1px solid #CBD5E1;\n"
"    border-bottom: none;\n"
"    border-top-left-radius: 4px;\n"
"    border-top-right-radius: 4px;\n"
"    margin-right: 2px;\n"
"}\n"
"\n"
"/* 1-\u044f \u0432\u043a\u043b\u0430\u0434\u043a\u0430 \u2014 \u043d\u0435\u0436\u043d\u043e-\u0437\u0435\u043b\u0451\u043d\u0430\u044f */\n"
"QTabBar::tab:first {\n"
"    background-color: #DCFCE7;\n"
"}\n"
"QTabBar::tab:first:selected {\n"
"    background-color: #E8F5E9;\n"
"    font-weight: bold;\n"
"}\n"
""
                        "\n"
"/* 2-\u044f \u0432\u043a\u043b\u0430\u0434\u043a\u0430 \u2014 \u0441\u0432\u0435\u0442\u043b\u043e-\u0441\u0435\u0440\u0430\u044f */\n"
"QTabBar::tab:middle {\n"
"    background-color: #E2E8F0;\n"
"}\n"
"QTabBar::tab:middle:selected {\n"
"    background-color: #F1F5F9;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"/* 3-\u044f \u0432\u043a\u043b\u0430\u0434\u043a\u0430 \u2014 \u043d\u0435\u0436\u043d\u043e-\u0433\u043e\u043b\u0443\u0431\u0430\u044f */\n"
"QTabBar::tab:last {\n"
"    background-color: #DBEAFE;\n"
"}\n"
"QTabBar::tab:last:selected {\n"
"    background-color: #E3F2FD;\n"
"    font-weight: bold;\n"
"}\n"
"")
        self.t_real = QWidget()
        self.t_real.setObjectName(u"t_real")
        self.gridLayout_2 = QGridLayout(self.t_real)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gb_shop_or_site = QGroupBox(self.t_real)
        self.gb_shop_or_site.setObjectName(u"gb_shop_or_site")
        self.verticalLayout = QVBoxLayout(self.gb_shop_or_site)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.pb_choose_shop_or_site = QPushButton(self.gb_shop_or_site)
        self.pb_choose_shop_or_site.setObjectName(u"pb_choose_shop_or_site")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.pb_choose_shop_or_site.sizePolicy().hasHeightForWidth())
        self.pb_choose_shop_or_site.setSizePolicy(sizePolicy)

        self.verticalLayout.addWidget(self.pb_choose_shop_or_site)

        self.pb_create_shop_or_site = QPushButton(self.gb_shop_or_site)
        self.pb_create_shop_or_site.setObjectName(u"pb_create_shop_or_site")
        sizePolicy.setHeightForWidth(self.pb_create_shop_or_site.sizePolicy().hasHeightForWidth())
        self.pb_create_shop_or_site.setSizePolicy(sizePolicy)

        self.verticalLayout.addWidget(self.pb_create_shop_or_site)

        self.pb_create_with_choosen_shop_or_site = QPushButton(self.gb_shop_or_site)
        self.pb_create_with_choosen_shop_or_site.setObjectName(u"pb_create_with_choosen_shop_or_site")
        self.pb_create_with_choosen_shop_or_site.setEnabled(False)
        sizePolicy.setHeightForWidth(self.pb_create_with_choosen_shop_or_site.sizePolicy().hasHeightForWidth())
        self.pb_create_with_choosen_shop_or_site.setSizePolicy(sizePolicy)

        self.verticalLayout.addWidget(self.pb_create_with_choosen_shop_or_site)


        self.gridLayout_2.addWidget(self.gb_shop_or_site, 0, 0, 1, 1)

        self.t_information_connections.addTab(self.t_real, "")
        self.t_legal = QWidget()
        self.t_legal.setObjectName(u"t_legal")
        self.gridLayout_3 = QGridLayout(self.t_legal)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.gb_legal_entitys = QGroupBox(self.t_legal)
        self.gb_legal_entitys.setObjectName(u"gb_legal_entitys")
        self.verticalLayout_2 = QVBoxLayout(self.gb_legal_entitys)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.pb_choose_legal_entity = QPushButton(self.gb_legal_entitys)
        self.pb_choose_legal_entity.setObjectName(u"pb_choose_legal_entity")
        sizePolicy.setHeightForWidth(self.pb_choose_legal_entity.sizePolicy().hasHeightForWidth())
        self.pb_choose_legal_entity.setSizePolicy(sizePolicy)

        self.verticalLayout_2.addWidget(self.pb_choose_legal_entity)

        self.pb_create_legal_entity = QPushButton(self.gb_legal_entitys)
        self.pb_create_legal_entity.setObjectName(u"pb_create_legal_entity")
        sizePolicy.setHeightForWidth(self.pb_create_legal_entity.sizePolicy().hasHeightForWidth())
        self.pb_create_legal_entity.setSizePolicy(sizePolicy)

        self.verticalLayout_2.addWidget(self.pb_create_legal_entity)

        self.pb_create_with_choosen_legal_entity = QPushButton(self.gb_legal_entitys)
        self.pb_create_with_choosen_legal_entity.setObjectName(u"pb_create_with_choosen_legal_entity")
        self.pb_create_with_choosen_legal_entity.setEnabled(False)
        sizePolicy.setHeightForWidth(self.pb_create_with_choosen_legal_entity.sizePolicy().hasHeightForWidth())
        self.pb_create_with_choosen_legal_entity.setSizePolicy(sizePolicy)

        self.verticalLayout_2.addWidget(self.pb_create_with_choosen_legal_entity)


        self.gridLayout_3.addWidget(self.gb_legal_entitys, 0, 0, 1, 1)

        self.t_information_connections.addTab(self.t_legal, "")
        self.t_management = QWidget()
        self.t_management.setObjectName(u"t_management")
        self.gridLayout_4 = QGridLayout(self.t_management)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.groupBox = QGroupBox(self.t_management)
        self.groupBox.setObjectName(u"groupBox")
        self.verticalLayout_3 = QVBoxLayout(self.groupBox)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.pb_choose_tender = QPushButton(self.groupBox)
        self.pb_choose_tender.setObjectName(u"pb_choose_tender")
        sizePolicy.setHeightForWidth(self.pb_choose_tender.sizePolicy().hasHeightForWidth())
        self.pb_choose_tender.setSizePolicy(sizePolicy)

        self.verticalLayout_3.addWidget(self.pb_choose_tender)

        self.pb_create_tender = QPushButton(self.groupBox)
        self.pb_create_tender.setObjectName(u"pb_create_tender")
        sizePolicy.setHeightForWidth(self.pb_create_tender.sizePolicy().hasHeightForWidth())
        self.pb_create_tender.setSizePolicy(sizePolicy)

        self.verticalLayout_3.addWidget(self.pb_create_tender)

        self.pb_create_with_choosen_tender = QPushButton(self.groupBox)
        self.pb_create_with_choosen_tender.setObjectName(u"pb_create_with_choosen_tender")
        self.pb_create_with_choosen_tender.setEnabled(False)
        sizePolicy.setHeightForWidth(self.pb_create_with_choosen_tender.sizePolicy().hasHeightForWidth())
        self.pb_create_with_choosen_tender.setSizePolicy(sizePolicy)

        self.verticalLayout_3.addWidget(self.pb_create_with_choosen_tender)


        self.gridLayout_4.addWidget(self.groupBox, 0, 0, 1, 1)

        self.t_information_connections.addTab(self.t_management, "")

        self.gridLayout.addWidget(self.t_information_connections, 0, 0, 1, 1)


        self.retranslateUi(f_information_connections)

        self.t_information_connections.setCurrentIndex(2)


        QMetaObject.connectSlotsByName(f_information_connections)
    # setupUi

    def retranslateUi(self, f_information_connections):
        f_information_connections.setWindowTitle(QCoreApplication.translate("f_information_connections", u"\u0418\u043d\u0444\u043e\u0440\u043c\u0430\u0446\u0438\u043e\u043d\u043d\u044b\u0435 \u0441\u0432\u044f\u0437\u0438", None))
        self.gb_shop_or_site.setTitle(QCoreApplication.translate("f_information_connections", u"\u0426\u0435\u0445 \u0438\u043b\u0438 \u043f\u043b\u043e\u0449\u0430\u0434\u043a\u0430", None))
        self.pb_choose_shop_or_site.setText(QCoreApplication.translate("f_information_connections", u"\u0412\u044b\u0431\u0440\u0430\u0442\u044c \u0446\u0435\u0445 \u0438\u043b\u0438 \u043f\u043b\u043e\u0449\u0430\u0434\u043a\u0443", None))
        self.pb_create_shop_or_site.setText(QCoreApplication.translate("f_information_connections", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u0446\u0435\u0445 \u0438\u043b\u0438 \u043f\u043b\u043e\u0449\u0430\u0434\u043a\u0443", None))
        self.pb_create_with_choosen_shop_or_site.setText(QCoreApplication.translate("f_information_connections", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u0446\u0435\u0445 \u0438\u043b\u0438 \u043f\u043b\u043e\u0449\u0430\u0434\u043a\u0443 \u043d\u0430 \u0431\u0430\u0437\u0435 \u0432\u044b\u0431\u0440\u0430\u043d\u043d\u043e\u0433\u043e", None))
        self.t_information_connections.setTabText(self.t_information_connections.indexOf(self.t_real), QCoreApplication.translate("f_information_connections", u"\u0424\u0438\u0437\u0438\u0447\u0435\u0441\u043a\u0438\u0435", None))
        self.gb_legal_entitys.setTitle(QCoreApplication.translate("f_information_connections", u"\u042e\u0440. \u043b\u0438\u0446\u0430", None))
        self.pb_choose_legal_entity.setText(QCoreApplication.translate("f_information_connections", u"\u0412\u044b\u0431\u0440\u0430\u0442\u044c \u044e\u0440.\u043b\u0438\u0446\u043e", None))
        self.pb_create_legal_entity.setText(QCoreApplication.translate("f_information_connections", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u044e\u0440.\u043b\u0438\u0446\u043e", None))
        self.pb_create_with_choosen_legal_entity.setText(QCoreApplication.translate("f_information_connections", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u044e\u0440.\u043b\u0438\u0446\u043e \u043d\u0430 \u0431\u0430\u0437\u0435 \u0432\u044b\u0431\u0440\u0430\u043d\u043d\u043e\u0433\u043e", None))
        self.t_information_connections.setTabText(self.t_information_connections.indexOf(self.t_legal), QCoreApplication.translate("f_information_connections", u"\u042e\u0440\u0438\u0434\u0438\u0447\u0435\u0441\u043a\u0438\u0435", None))
        self.groupBox.setTitle(QCoreApplication.translate("f_information_connections", u"\u0417\u0430\u044f\u0432\u043a\u0438 (\u043d\u0430 \u043e\u0434\u0438\u043d \u043a\u0440\u0430\u043d) \u0438\u043b\u0438 \u0442\u0435\u043d\u0434\u0435\u0440\u044b (\u043d\u0430 \u043d\u0435\u0441\u043a\u043e\u043b\u044c\u043a\u043e)", None))
        self.pb_choose_tender.setText(QCoreApplication.translate("f_information_connections", u"\u0412\u044b\u0431\u0440\u0430\u0442\u044c \u0442\u0435\u043d\u0434\u0435\u0440 \u0438\u043b\u0438 \u0437\u0430\u044f\u0432\u043a\u0443", None))
        self.pb_create_tender.setText(QCoreApplication.translate("f_information_connections", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u0442\u0435\u043d\u0434\u0435\u0440 \u0438\u043b\u0438 \u0437\u0430\u044f\u0432\u043a\u0443", None))
        self.pb_create_with_choosen_tender.setText(QCoreApplication.translate("f_information_connections", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u0442\u0435\u043d\u0434\u0435\u0440 \u0438\u043b\u0438 \u0437\u0430\u044f\u0432\u043a\u0443 \u043d\u0430 \u0431\u0430\u0437\u0435 \u0432\u044b\u0431\u0440\u0430\u043d\u043d\u043e\u0433\u043e", None))
        self.t_information_connections.setTabText(self.t_information_connections.indexOf(self.t_management), QCoreApplication.translate("f_information_connections", u"\u041e\u0440\u0433\u0430\u043d\u0438\u0437\u0430\u0446\u0438\u043e\u043d\u043d\u044b\u0435", None))
    # retranslateUi

