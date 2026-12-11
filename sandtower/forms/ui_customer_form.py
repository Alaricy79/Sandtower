# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'customer_form.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QGroupBox,
    QLineEdit, QSizePolicy, QTextEdit, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(806, 300)
        self.gb_customer = QGroupBox(Form)
        self.gb_customer.setObjectName(u"gb_customer")
        self.gb_customer.setGeometry(QRect(20, 20, 751, 251))
        self.cb_property_form = QComboBox(self.gb_customer)
        self.cb_property_form.addItem("")
        self.cb_property_form.addItem("")
        self.cb_property_form.addItem("")
        self.cb_property_form.addItem("")
        self.cb_property_form.addItem("")
        self.cb_property_form.addItem("")
        self.cb_property_form.addItem("")
        self.cb_property_form.setObjectName(u"cb_property_form")
        self.cb_property_form.setGeometry(QRect(10, 50, 69, 22))
        self.le_name = QLineEdit(self.gb_customer)
        self.le_name.setObjectName(u"le_name")
        self.le_name.setGeometry(QRect(90, 50, 181, 22))
        self.dateEdit = QDateEdit(self.gb_customer)
        self.dateEdit.setObjectName(u"dateEdit")
        self.dateEdit.setGeometry(QRect(290, 50, 110, 22))
        self.dateEdit.setDateTime(QDateTime(QDate(2000, 1, 1), QTime(0, 0, 0)))
        self.textEdit = QTextEdit(self.gb_customer)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setGeometry(QRect(420, 50, 311, 171))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.gb_customer.setTitle(QCoreApplication.translate("Form", u"\u0417\u0430\u043a\u0430\u0437\u0447\u0438\u043a", None))
        self.cb_property_form.setItemText(0, QCoreApplication.translate("Form", u"\u041e\u041e\u041e", None))
        self.cb_property_form.setItemText(1, QCoreApplication.translate("Form", u"-", None))
        self.cb_property_form.setItemText(2, QCoreApplication.translate("Form", u"\u0424\u041b", None))
        self.cb_property_form.setItemText(3, QCoreApplication.translate("Form", u"\u0418\u041f", None))
        self.cb_property_form.setItemText(4, QCoreApplication.translate("Form", u"\u0410\u041e", None))
        self.cb_property_form.setItemText(5, QCoreApplication.translate("Form", u"\u041e\u0410\u041e", None))
        self.cb_property_form.setItemText(6, QCoreApplication.translate("Form", u"\u0417\u0410\u041e", None))

    # retranslateUi

