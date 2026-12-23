# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'shop_card_form.ui'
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
from PySide6.QtWidgets import (QApplication, QGroupBox, QSizePolicy, QWidget)

from my_widgets.files_group_box import FilesGroupBox

class Ui_Shop_or_site_card_form(object):
    def setupUi(self, Shop_or_site_card_form):
        if not Shop_or_site_card_form.objectName():
            Shop_or_site_card_form.setObjectName(u"Shop_or_site_card_form")
        Shop_or_site_card_form.resize(789, 554)
        self.gb_description = QGroupBox(Shop_or_site_card_form)
        self.gb_description.setObjectName(u"gb_description")
        self.gb_description.setGeometry(QRect(30, 20, 581, 81))
        self.gb_climate = QGroupBox(Shop_or_site_card_form)
        self.gb_climate.setObjectName(u"gb_climate")
        self.gb_climate.setGeometry(QRect(310, 110, 301, 151))
        self.gb_geometry = QGroupBox(Shop_or_site_card_form)
        self.gb_geometry.setObjectName(u"gb_geometry")
        self.gb_geometry.setGeometry(QRect(30, 110, 271, 151))
        self.gb_profile = QGroupBox(Shop_or_site_card_form)
        self.gb_profile.setObjectName(u"gb_profile")
        self.gb_profile.setGeometry(QRect(30, 270, 581, 80))
        self.gb_shop_files = FilesGroupBox(Shop_or_site_card_form)
        self.gb_shop_files.setObjectName(u"gb_shop_files")
        self.gb_shop_files.setGeometry(QRect(30, 350, 261, 151))
        self.groupBox_2 = QGroupBox(Shop_or_site_card_form)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.groupBox_2.setGeometry(QRect(320, 350, 291, 141))

        self.retranslateUi(Shop_or_site_card_form)

        QMetaObject.connectSlotsByName(Shop_or_site_card_form)
    # setupUi

    def retranslateUi(self, Shop_or_site_card_form):
        Shop_or_site_card_form.setWindowTitle(QCoreApplication.translate("Shop_or_site_card_form", u"Form", None))
        self.gb_description.setTitle(QCoreApplication.translate("Shop_or_site_card_form", u"\u041e\u043f\u0438\u0441\u0430\u043d\u0438\u0435", None))
        self.gb_climate.setTitle(QCoreApplication.translate("Shop_or_site_card_form", u"\u041a\u043b\u0438\u043c\u0430\u0442", None))
        self.gb_geometry.setTitle(QCoreApplication.translate("Shop_or_site_card_form", u"\u0413\u0435\u043e\u043c\u0435\u0442\u0440\u0438\u044f", None))
        self.gb_profile.setTitle(QCoreApplication.translate("Shop_or_site_card_form", u"\u041f\u0440\u043e\u0444\u0438\u043b\u044c", None))
        self.gb_shop_files.setTitle(QCoreApplication.translate("Shop_or_site_card_form", u"\u0424\u0430\u0439\u043b\u044b", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("Shop_or_site_card_form", u"\u041a\u043e\u043c\u0435\u043d\u0442\u0430\u0440\u0438\u0438", None))
    # retranslateUi

