# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'customer_card_form.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QGroupBox,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

from my_widgets.entity_profile_group_box import EntityProfileGroupBox
from my_widgets.files_group_box import FilesGroupBox

class Ui_customer_card_form(object):
    def setupUi(self, customer_card_form):
        if not customer_card_form.objectName():
            customer_card_form.setObjectName(u"customer_card_form")
        customer_card_form.resize(774, 761)
        self.gridLayout_5 = QGridLayout(customer_card_form)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.pb_save_customer = QPushButton(customer_card_form)
        self.pb_save_customer.setObjectName(u"pb_save_customer")

        self.horizontalLayout.addWidget(self.pb_save_customer)

        self.pb_delete_customer = QPushButton(customer_card_form)
        self.pb_delete_customer.setObjectName(u"pb_delete_customer")

        self.horizontalLayout.addWidget(self.pb_delete_customer)


        self.gridLayout_5.addLayout(self.horizontalLayout, 1, 0, 1, 2)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.gb_description = QGroupBox(customer_card_form)
        self.gb_description.setObjectName(u"gb_description")
        self.gb_description.setMinimumSize(QSize(0, 100))
        self.gb_description.setMaximumSize(QSize(16777215, 80))
        self.gb_description.setStyleSheet(u"")
        self.gridLayout = QGridLayout(self.gb_description)
        self.gridLayout.setObjectName(u"gridLayout")
        self.lb_id_on_form = QLabel(self.gb_description)
        self.lb_id_on_form.setObjectName(u"lb_id_on_form")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.lb_id_on_form.sizePolicy().hasHeightForWidth())
        self.lb_id_on_form.setSizePolicy(sizePolicy)

        self.gridLayout.addWidget(self.lb_id_on_form, 0, 0, 1, 1)

        self.lb_customer_id = QLabel(self.gb_description)
        self.lb_customer_id.setObjectName(u"lb_customer_id")
        sizePolicy.setHeightForWidth(self.lb_customer_id.sizePolicy().hasHeightForWidth())
        self.lb_customer_id.setSizePolicy(sizePolicy)

        self.gridLayout.addWidget(self.lb_customer_id, 0, 1, 1, 1)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer, 0, 2, 1, 4)

        self.lb_customer_name_on_form = QLabel(self.gb_description)
        self.lb_customer_name_on_form.setObjectName(u"lb_customer_name_on_form")
        sizePolicy.setHeightForWidth(self.lb_customer_name_on_form.sizePolicy().hasHeightForWidth())
        self.lb_customer_name_on_form.setSizePolicy(sizePolicy)

        self.gridLayout.addWidget(self.lb_customer_name_on_form, 1, 0, 1, 3)

        self.le_customer_name = QLineEdit(self.gb_description)
        self.le_customer_name.setObjectName(u"le_customer_name")

        self.gridLayout.addWidget(self.le_customer_name, 1, 3, 1, 3)

        self.lb_ownership_on_form = QLabel(self.gb_description)
        self.lb_ownership_on_form.setObjectName(u"lb_ownership_on_form")

        self.gridLayout.addWidget(self.lb_ownership_on_form, 2, 0, 1, 4)

        self.cb_ownership = QComboBox(self.gb_description)
        self.cb_ownership.setObjectName(u"cb_ownership")

        self.gridLayout.addWidget(self.cb_ownership, 2, 4, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(143, 14, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_2, 2, 5, 1, 1)


        self.verticalLayout.addWidget(self.gb_description)

        self.gb_profile = EntityProfileGroupBox(customer_card_form)
        self.gb_profile.setObjectName(u"gb_profile")
        self.gridLayout_3 = QGridLayout(self.gb_profile)
        self.gridLayout_3.setObjectName(u"gridLayout_3")

        self.verticalLayout.addWidget(self.gb_profile)


        self.gridLayout_5.addLayout(self.verticalLayout, 0, 0, 1, 1)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.gb_customer_files = FilesGroupBox(customer_card_form)
        self.gb_customer_files.setObjectName(u"gb_customer_files")

        self.verticalLayout_2.addWidget(self.gb_customer_files)


        self.gridLayout_5.addLayout(self.verticalLayout_2, 0, 1, 1, 1)

        self.gridLayout_5.setColumnStretch(0, 1)
        self.gridLayout_5.setColumnStretch(1, 1)

        self.retranslateUi(customer_card_form)

        QMetaObject.connectSlotsByName(customer_card_form)
    # setupUi

    def retranslateUi(self, customer_card_form):
        customer_card_form.setWindowTitle(QCoreApplication.translate("customer_card_form", u"\u041a\u0430\u0440\u0442\u043e\u0447\u043a\u0430 \u0437\u0430\u043a\u0430\u0437\u0447\u0438\u043a\u0430", None))
        self.pb_save_customer.setText(QCoreApplication.translate("customer_card_form", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.pb_delete_customer.setText(QCoreApplication.translate("customer_card_form", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c", None))
        self.gb_description.setTitle(QCoreApplication.translate("customer_card_form", u"\u041e\u043f\u0438\u0441\u0430\u043d\u0438\u0435", None))
        self.lb_id_on_form.setText(QCoreApplication.translate("customer_card_form", u"ID:", None))
        self.lb_customer_id.setText(QCoreApplication.translate("customer_card_form", u"000000", None))
        self.lb_customer_name_on_form.setText(QCoreApplication.translate("customer_card_form", u"\u041d\u0430\u0438\u043c\u0435\u043d\u043e\u0432\u0430\u043d\u0438\u0435:", None))
        self.lb_ownership_on_form.setText(QCoreApplication.translate("customer_card_form", u"\u0424\u043e\u0440\u043c\u0430 \u0441\u043e\u0431\u0441\u0442\u0432\u0435\u043d\u043d\u043e\u0441\u0442\u0438:", None))
        self.gb_profile.setTitle(QCoreApplication.translate("customer_card_form", u"\u041f\u0440\u043e\u0444\u0438\u043b\u044c", None))
        self.gb_customer_files.setTitle(QCoreApplication.translate("customer_card_form", u"\u0424\u0430\u0439\u043b\u044b", None))
    # retranslateUi

