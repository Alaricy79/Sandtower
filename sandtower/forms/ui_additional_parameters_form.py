# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'additional_parameters_form.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QGridLayout,
    QGroupBox, QLabel, QSizePolicy, QTextBrowser,
    QWidget)

class Ui_AdditionalParametersForm(object):
    def setupUi(self, AdditionalParametersForm):
        if not AdditionalParametersForm.objectName():
            AdditionalParametersForm.setObjectName(u"AdditionalParametersForm")
        AdditionalParametersForm.resize(523, 485)
        self.gridLayout = QGridLayout(AdditionalParametersForm)
        self.gridLayout.setObjectName(u"gridLayout")
        self.lb_description = QLabel(AdditionalParametersForm)
        self.lb_description.setObjectName(u"lb_description")
        self.lb_description.setWordWrap(True)

        self.gridLayout.addWidget(self.lb_description, 0, 0, 1, 2)

        self.gb_main_hoist = QGroupBox(AdditionalParametersForm)
        self.gb_main_hoist.setObjectName(u"gb_main_hoist")
        self.formLayout_main_hoist = QFormLayout(self.gb_main_hoist)
        self.formLayout_main_hoist.setObjectName(u"formLayout_main_hoist")
        self.lb_main_hook = QLabel(self.gb_main_hoist)
        self.lb_main_hook.setObjectName(u"lb_main_hook")

        self.formLayout_main_hoist.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lb_main_hook)

        self.cb_main_hook = QComboBox(self.gb_main_hoist)
        self.cb_main_hook.setObjectName(u"cb_main_hook")

        self.formLayout_main_hoist.setWidget(0, QFormLayout.ItemRole.FieldRole, self.cb_main_hook)

        self.lb_main_rope = QLabel(self.gb_main_hoist)
        self.lb_main_rope.setObjectName(u"lb_main_rope")

        self.formLayout_main_hoist.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lb_main_rope)

        self.cb_main_rope = QComboBox(self.gb_main_hoist)
        self.cb_main_rope.setObjectName(u"cb_main_rope")

        self.formLayout_main_hoist.setWidget(1, QFormLayout.ItemRole.FieldRole, self.cb_main_rope)

        self.lb_main_reducer = QLabel(self.gb_main_hoist)
        self.lb_main_reducer.setObjectName(u"lb_main_reducer")

        self.formLayout_main_hoist.setWidget(2, QFormLayout.ItemRole.LabelRole, self.lb_main_reducer)

        self.cb_main_reducer = QComboBox(self.gb_main_hoist)
        self.cb_main_reducer.setObjectName(u"cb_main_reducer")

        self.formLayout_main_hoist.setWidget(2, QFormLayout.ItemRole.FieldRole, self.cb_main_reducer)

        self.lb_main_motor = QLabel(self.gb_main_hoist)
        self.lb_main_motor.setObjectName(u"lb_main_motor")

        self.formLayout_main_hoist.setWidget(3, QFormLayout.ItemRole.LabelRole, self.lb_main_motor)

        self.cb_main_motor = QComboBox(self.gb_main_hoist)
        self.cb_main_motor.setObjectName(u"cb_main_motor")

        self.formLayout_main_hoist.setWidget(3, QFormLayout.ItemRole.FieldRole, self.cb_main_motor)

        self.lb_main_brake = QLabel(self.gb_main_hoist)
        self.lb_main_brake.setObjectName(u"lb_main_brake")

        self.formLayout_main_hoist.setWidget(4, QFormLayout.ItemRole.LabelRole, self.lb_main_brake)

        self.cb_main_brake = QComboBox(self.gb_main_hoist)
        self.cb_main_brake.setObjectName(u"cb_main_brake")

        self.formLayout_main_hoist.setWidget(4, QFormLayout.ItemRole.FieldRole, self.cb_main_brake)


        self.gridLayout.addWidget(self.gb_main_hoist, 1, 0, 1, 1)

        self.tb_additional_parameters = QTextBrowser(AdditionalParametersForm)
        self.tb_additional_parameters.setObjectName(u"tb_additional_parameters")

        self.gridLayout.addWidget(self.tb_additional_parameters, 1, 1, 3, 1)

        self.gb_aux_hoist = QGroupBox(AdditionalParametersForm)
        self.gb_aux_hoist.setObjectName(u"gb_aux_hoist")
        self.formLayout_aux_hoist = QFormLayout(self.gb_aux_hoist)
        self.formLayout_aux_hoist.setObjectName(u"formLayout_aux_hoist")
        self.lb_aux_hook = QLabel(self.gb_aux_hoist)
        self.lb_aux_hook.setObjectName(u"lb_aux_hook")

        self.formLayout_aux_hoist.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lb_aux_hook)

        self.cb_aux_hook = QComboBox(self.gb_aux_hoist)
        self.cb_aux_hook.setObjectName(u"cb_aux_hook")

        self.formLayout_aux_hoist.setWidget(0, QFormLayout.ItemRole.FieldRole, self.cb_aux_hook)

        self.lb_aux_rope = QLabel(self.gb_aux_hoist)
        self.lb_aux_rope.setObjectName(u"lb_aux_rope")

        self.formLayout_aux_hoist.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lb_aux_rope)

        self.cb_aux_rope = QComboBox(self.gb_aux_hoist)
        self.cb_aux_rope.setObjectName(u"cb_aux_rope")

        self.formLayout_aux_hoist.setWidget(1, QFormLayout.ItemRole.FieldRole, self.cb_aux_rope)

        self.lb_aux_reducer = QLabel(self.gb_aux_hoist)
        self.lb_aux_reducer.setObjectName(u"lb_aux_reducer")

        self.formLayout_aux_hoist.setWidget(2, QFormLayout.ItemRole.LabelRole, self.lb_aux_reducer)

        self.cb_aux_reducer = QComboBox(self.gb_aux_hoist)
        self.cb_aux_reducer.setObjectName(u"cb_aux_reducer")

        self.formLayout_aux_hoist.setWidget(2, QFormLayout.ItemRole.FieldRole, self.cb_aux_reducer)

        self.lb_aux_motor = QLabel(self.gb_aux_hoist)
        self.lb_aux_motor.setObjectName(u"lb_aux_motor")

        self.formLayout_aux_hoist.setWidget(3, QFormLayout.ItemRole.LabelRole, self.lb_aux_motor)

        self.cb_aux_motor = QComboBox(self.gb_aux_hoist)
        self.cb_aux_motor.setObjectName(u"cb_aux_motor")

        self.formLayout_aux_hoist.setWidget(3, QFormLayout.ItemRole.FieldRole, self.cb_aux_motor)

        self.lb_aux_brake = QLabel(self.gb_aux_hoist)
        self.lb_aux_brake.setObjectName(u"lb_aux_brake")

        self.formLayout_aux_hoist.setWidget(4, QFormLayout.ItemRole.LabelRole, self.lb_aux_brake)

        self.cb_aux_brake = QComboBox(self.gb_aux_hoist)
        self.cb_aux_brake.setObjectName(u"cb_aux_brake")

        self.formLayout_aux_hoist.setWidget(4, QFormLayout.ItemRole.FieldRole, self.cb_aux_brake)


        self.gridLayout.addWidget(self.gb_aux_hoist, 2, 0, 1, 1)

        self.gb_bridge = QGroupBox(AdditionalParametersForm)
        self.gb_bridge.setObjectName(u"gb_bridge")
        self.formLayout_bridge = QFormLayout(self.gb_bridge)
        self.formLayout_bridge.setObjectName(u"formLayout_bridge")
        self.lb_bridge_reducer = QLabel(self.gb_bridge)
        self.lb_bridge_reducer.setObjectName(u"lb_bridge_reducer")

        self.formLayout_bridge.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lb_bridge_reducer)

        self.cb_bridge_reducer = QComboBox(self.gb_bridge)
        self.cb_bridge_reducer.setObjectName(u"cb_bridge_reducer")

        self.formLayout_bridge.setWidget(0, QFormLayout.ItemRole.FieldRole, self.cb_bridge_reducer)

        self.lb_bridge_motor = QLabel(self.gb_bridge)
        self.lb_bridge_motor.setObjectName(u"lb_bridge_motor")

        self.formLayout_bridge.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lb_bridge_motor)

        self.cb_bridge_motor = QComboBox(self.gb_bridge)
        self.cb_bridge_motor.setObjectName(u"cb_bridge_motor")

        self.formLayout_bridge.setWidget(1, QFormLayout.ItemRole.FieldRole, self.cb_bridge_motor)


        self.gridLayout.addWidget(self.gb_bridge, 3, 0, 1, 1)

        self.gridLayout.setColumnStretch(0, 2)
        self.gridLayout.setColumnStretch(1, 1)

        self.retranslateUi(AdditionalParametersForm)

        QMetaObject.connectSlotsByName(AdditionalParametersForm)
    # setupUi

    def retranslateUi(self, AdditionalParametersForm):
        AdditionalParametersForm.setWindowTitle(QCoreApplication.translate("AdditionalParametersForm", u"\u0414\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u044b\u0435 \u043f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b \u043a\u0440\u0430\u043d\u0430", None))
        self.lb_description.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0412\u044b\u0431\u0435\u0440\u0438\u0442\u0435 \u0441\u0442\u0430\u043d\u0434\u0430\u0440\u0442\u044b \u043a\u043e\u043c\u043f\u043b\u0435\u043a\u0442\u0443\u044e\u0449\u0438\u0445. \u0421\u043f\u0438\u0441\u043a\u0438 \u0437\u0430\u0433\u0440\u0443\u0436\u0430\u044e\u0442\u0441\u044f \u0438\u0437 Excel-\u0441\u043f\u0440\u0430\u0432\u043e\u0447\u043d\u0438\u043a\u043e\u0432 crane.", None))
        self.gb_main_hoist.setTitle(QCoreApplication.translate("AdditionalParametersForm", u"\u0413\u043b\u0430\u0432\u043d\u044b\u0439 \u043f\u043e\u0434\u044a\u0451\u043c", None))
        self.lb_main_hook.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u0440\u044e\u043a", None))
        self.lb_main_rope.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u0430\u043d\u0430\u0442", None))
        self.lb_main_reducer.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0420\u0435\u0434\u0443\u043a\u0442\u043e\u0440", None))
        self.lb_main_motor.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0414\u0432\u0438\u0433\u0430\u0442\u0435\u043b\u044c", None))
        self.lb_main_brake.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0422\u043e\u0440\u043c\u043e\u0437", None))
        self.gb_aux_hoist.setTitle(QCoreApplication.translate("AdditionalParametersForm", u"\u0412\u0441\u043f\u043e\u043c\u043e\u0433\u0430\u0442\u0435\u043b\u044c\u043d\u044b\u0439 \u043f\u043e\u0434\u044a\u0451\u043c", None))
        self.lb_aux_hook.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u0440\u044e\u043a", None))
        self.lb_aux_rope.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u0430\u043d\u0430\u0442", None))
        self.lb_aux_reducer.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0420\u0435\u0434\u0443\u043a\u0442\u043e\u0440", None))
        self.lb_aux_motor.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0414\u0432\u0438\u0433\u0430\u0442\u0435\u043b\u044c", None))
        self.lb_aux_brake.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0422\u043e\u0440\u043c\u043e\u0437", None))
        self.gb_bridge.setTitle(QCoreApplication.translate("AdditionalParametersForm", u"\u041f\u0435\u0440\u0435\u0434\u0432\u0438\u0436\u0435\u043d\u0438\u0435 \u043c\u043e\u0441\u0442\u0430", None))
        self.lb_bridge_reducer.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0420\u0435\u0434\u0443\u043a\u0442\u043e\u0440", None))
        self.lb_bridge_motor.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0414\u0432\u0438\u0433\u0430\u0442\u0435\u043b\u044c", None))
    # retranslateUi

