# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'table_search_and_choose_form.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QGroupBox, QHeaderView,
    QLineEdit, QSizePolicy, QTableView, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(653, 583)
        self.gridLayout = QGridLayout(Form)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gb_table = QGroupBox(Form)
        self.gb_table.setObjectName(u"gb_table")
        self.gridLayout_2 = QGridLayout(self.gb_table)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.le_search = QLineEdit(self.gb_table)
        self.le_search.setObjectName(u"le_search")

        self.gridLayout_2.addWidget(self.le_search, 0, 0, 1, 1)

        self.tv_data_table = QTableView(self.gb_table)
        self.tv_data_table.setObjectName(u"tv_data_table")

        self.gridLayout_2.addWidget(self.tv_data_table, 1, 0, 1, 1)


        self.gridLayout.addWidget(self.gb_table, 0, 0, 1, 1)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.gb_table.setTitle(QCoreApplication.translate("Form", u"\u041f\u043e\u0438\u0441\u043a \u0438 \u0432\u044b\u0431\u043e\u0440 \u0441\u0443\u0449\u043d\u043e\u0441\u0442\u0438", None))
    # retranslateUi

