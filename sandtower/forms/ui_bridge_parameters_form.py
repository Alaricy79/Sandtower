# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'bridge_parameters_form.ui'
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
from PySide6.QtWidgets import (QApplication, QDoubleSpinBox, QFormLayout, QGroupBox,
    QLabel, QSizePolicy, QSpacerItem, QSpinBox,
    QVBoxLayout, QWidget)

class Ui_BridgeParametersForm(object):
    def setupUi(self, BridgeParametersForm):
        if not BridgeParametersForm.objectName():
            BridgeParametersForm.setObjectName(u"BridgeParametersForm")
        BridgeParametersForm.resize(520, 300)
        self.verticalLayout_main = QVBoxLayout(BridgeParametersForm)
        self.verticalLayout_main.setObjectName(u"verticalLayout_main")
        self.gb_bridge_parameters = QGroupBox(BridgeParametersForm)
        self.gb_bridge_parameters.setObjectName(u"gb_bridge_parameters")
        self.formLayout_bridge_parameters = QFormLayout(self.gb_bridge_parameters)
        self.formLayout_bridge_parameters.setObjectName(u"formLayout_bridge_parameters")
        self.lb_crane_span = QLabel(self.gb_bridge_parameters)
        self.lb_crane_span.setObjectName(u"lb_crane_span")

        self.formLayout_bridge_parameters.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lb_crane_span)

        self.dsb_crane_span = QDoubleSpinBox(self.gb_bridge_parameters)
        self.dsb_crane_span.setObjectName(u"dsb_crane_span")
        self.dsb_crane_span.setDecimals(3)

        self.formLayout_bridge_parameters.setWidget(0, QFormLayout.ItemRole.FieldRole, self.dsb_crane_span)

        self.lb_bridge_wheel_count = QLabel(self.gb_bridge_parameters)
        self.lb_bridge_wheel_count.setObjectName(u"lb_bridge_wheel_count")

        self.formLayout_bridge_parameters.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lb_bridge_wheel_count)

        self.sb_bridge_wheel_count = QSpinBox(self.gb_bridge_parameters)
        self.sb_bridge_wheel_count.setObjectName(u"sb_bridge_wheel_count")
        self.sb_bridge_wheel_count.setMinimum(4)
        self.sb_bridge_wheel_count.setMaximum(16)
        self.sb_bridge_wheel_count.setSingleStep(4)

        self.formLayout_bridge_parameters.setWidget(1, QFormLayout.ItemRole.FieldRole, self.sb_bridge_wheel_count)

        self.lb_bridge_wheel_diameter = QLabel(self.gb_bridge_parameters)
        self.lb_bridge_wheel_diameter.setObjectName(u"lb_bridge_wheel_diameter")

        self.formLayout_bridge_parameters.setWidget(2, QFormLayout.ItemRole.LabelRole, self.lb_bridge_wheel_diameter)

        self.dsb_bridge_wheel_diameter = QDoubleSpinBox(self.gb_bridge_parameters)
        self.dsb_bridge_wheel_diameter.setObjectName(u"dsb_bridge_wheel_diameter")
        self.dsb_bridge_wheel_diameter.setMaximum(5000.000000000000000)
        self.dsb_bridge_wheel_diameter.setDecimals(1)

        self.formLayout_bridge_parameters.setWidget(2, QFormLayout.ItemRole.FieldRole, self.dsb_bridge_wheel_diameter)


        self.verticalLayout_main.addWidget(self.gb_bridge_parameters)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_main.addItem(self.verticalSpacer)


        self.retranslateUi(BridgeParametersForm)

        QMetaObject.connectSlotsByName(BridgeParametersForm)
    # setupUi

    def retranslateUi(self, BridgeParametersForm):
        BridgeParametersForm.setWindowTitle(QCoreApplication.translate("BridgeParametersForm", u"\u041f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b \u043c\u043e\u0441\u0442\u0430", None))
        self.gb_bridge_parameters.setTitle(QCoreApplication.translate("BridgeParametersForm", u"\u041f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b \u043c\u043e\u0441\u0442\u0430", None))
        self.lb_crane_span.setText(QCoreApplication.translate("BridgeParametersForm", u"\u041f\u0440\u043e\u043b\u0451\u0442 \u043a\u0440\u0430\u043d\u0430, \u043c", None))
        self.lb_bridge_wheel_count.setText(QCoreApplication.translate("BridgeParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u043a\u043e\u043b\u0451\u0441", None))
        self.lb_bridge_wheel_diameter.setText(QCoreApplication.translate("BridgeParametersForm", u"\u0414\u0438\u0430\u043c\u0435\u0442\u0440 \u043a\u043e\u043b\u0435\u0441\u0430, \u043c\u043c", None))
    # retranslateUi

