# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'crane_standards_form.ui'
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
    QLabel, QSizePolicy, QTextBrowser, QVBoxLayout,
    QWidget)

class Ui_CraneStandardsForm(object):
    def setupUi(self, CraneStandardsForm):
        if not CraneStandardsForm.objectName():
            CraneStandardsForm.setObjectName(u"CraneStandardsForm")
        CraneStandardsForm.resize(311, 713)
        self.verticalLayout_main = QVBoxLayout(CraneStandardsForm)
        self.verticalLayout_main.setObjectName(u"verticalLayout_main")
        self.gb_bridge_standards = QGroupBox(CraneStandardsForm)
        self.gb_bridge_standards.setObjectName(u"gb_bridge_standards")
        self.grid_gb_bridge_standards = QGridLayout(self.gb_bridge_standards)
        self.grid_gb_bridge_standards.setObjectName(u"grid_gb_bridge_standards")
        self.lb_std_bridge_red = QLabel(self.gb_bridge_standards)
        self.lb_std_bridge_red.setObjectName(u"lb_std_bridge_red")

        self.grid_gb_bridge_standards.addWidget(self.lb_std_bridge_red, 0, 0, 1, 1)

        self.cb_std_bridge_red = QComboBox(self.gb_bridge_standards)
        self.cb_std_bridge_red.setObjectName(u"cb_std_bridge_red")

        self.grid_gb_bridge_standards.addWidget(self.cb_std_bridge_red, 0, 1, 1, 1)

        self.lb_std_bridge_mot = QLabel(self.gb_bridge_standards)
        self.lb_std_bridge_mot.setObjectName(u"lb_std_bridge_mot")

        self.grid_gb_bridge_standards.addWidget(self.lb_std_bridge_mot, 1, 0, 1, 1)

        self.cb_std_bridge_mot = QComboBox(self.gb_bridge_standards)
        self.cb_std_bridge_mot.setObjectName(u"cb_std_bridge_mot")

        self.grid_gb_bridge_standards.addWidget(self.cb_std_bridge_mot, 1, 1, 1, 1)

        self.grid_gb_bridge_standards.setColumnStretch(0, 2)
        self.grid_gb_bridge_standards.setColumnStretch(1, 1)

        self.verticalLayout_main.addWidget(self.gb_bridge_standards)

        self.gb_main_hoist_standards = QGroupBox(CraneStandardsForm)
        self.gb_main_hoist_standards.setObjectName(u"gb_main_hoist_standards")
        self.grid_gb_main_hoist_standards = QGridLayout(self.gb_main_hoist_standards)
        self.grid_gb_main_hoist_standards.setObjectName(u"grid_gb_main_hoist_standards")
        self.lb_std_hook = QLabel(self.gb_main_hoist_standards)
        self.lb_std_hook.setObjectName(u"lb_std_hook")

        self.grid_gb_main_hoist_standards.addWidget(self.lb_std_hook, 0, 0, 1, 1)

        self.cb_std_hook = QComboBox(self.gb_main_hoist_standards)
        self.cb_std_hook.setObjectName(u"cb_std_hook")

        self.grid_gb_main_hoist_standards.addWidget(self.cb_std_hook, 0, 1, 1, 1)

        self.lb_std_rope = QLabel(self.gb_main_hoist_standards)
        self.lb_std_rope.setObjectName(u"lb_std_rope")

        self.grid_gb_main_hoist_standards.addWidget(self.lb_std_rope, 1, 0, 1, 1)

        self.cb_std_rope = QComboBox(self.gb_main_hoist_standards)
        self.cb_std_rope.setObjectName(u"cb_std_rope")

        self.grid_gb_main_hoist_standards.addWidget(self.cb_std_rope, 1, 1, 1, 1)

        self.lb_std_hoist_red = QLabel(self.gb_main_hoist_standards)
        self.lb_std_hoist_red.setObjectName(u"lb_std_hoist_red")

        self.grid_gb_main_hoist_standards.addWidget(self.lb_std_hoist_red, 2, 0, 1, 1)

        self.cb_std_hoist_red = QComboBox(self.gb_main_hoist_standards)
        self.cb_std_hoist_red.setObjectName(u"cb_std_hoist_red")

        self.grid_gb_main_hoist_standards.addWidget(self.cb_std_hoist_red, 2, 1, 1, 1)

        self.lb_std_hoist_mot = QLabel(self.gb_main_hoist_standards)
        self.lb_std_hoist_mot.setObjectName(u"lb_std_hoist_mot")

        self.grid_gb_main_hoist_standards.addWidget(self.lb_std_hoist_mot, 3, 0, 1, 1)

        self.cb_std_hoist_mot = QComboBox(self.gb_main_hoist_standards)
        self.cb_std_hoist_mot.setObjectName(u"cb_std_hoist_mot")

        self.grid_gb_main_hoist_standards.addWidget(self.cb_std_hoist_mot, 3, 1, 1, 1)

        self.lb_std_hoist_brake = QLabel(self.gb_main_hoist_standards)
        self.lb_std_hoist_brake.setObjectName(u"lb_std_hoist_brake")

        self.grid_gb_main_hoist_standards.addWidget(self.lb_std_hoist_brake, 4, 0, 1, 1)

        self.cb_std_hoist_brake = QComboBox(self.gb_main_hoist_standards)
        self.cb_std_hoist_brake.setObjectName(u"cb_std_hoist_brake")

        self.grid_gb_main_hoist_standards.addWidget(self.cb_std_hoist_brake, 4, 1, 1, 1)

        self.grid_gb_main_hoist_standards.setColumnStretch(0, 2)
        self.grid_gb_main_hoist_standards.setColumnStretch(1, 1)

        self.verticalLayout_main.addWidget(self.gb_main_hoist_standards)

        self.gb_aux_hoist_standards = QGroupBox(CraneStandardsForm)
        self.gb_aux_hoist_standards.setObjectName(u"gb_aux_hoist_standards")
        self.grid_gb_aux_hoist_standards = QGridLayout(self.gb_aux_hoist_standards)
        self.grid_gb_aux_hoist_standards.setObjectName(u"grid_gb_aux_hoist_standards")
        self.lb_aux_std_hook = QLabel(self.gb_aux_hoist_standards)
        self.lb_aux_std_hook.setObjectName(u"lb_aux_std_hook")

        self.grid_gb_aux_hoist_standards.addWidget(self.lb_aux_std_hook, 0, 0, 1, 1)

        self.cb_aux_std_hook = QComboBox(self.gb_aux_hoist_standards)
        self.cb_aux_std_hook.setObjectName(u"cb_aux_std_hook")

        self.grid_gb_aux_hoist_standards.addWidget(self.cb_aux_std_hook, 0, 1, 1, 1)

        self.lb_aux_std_rope = QLabel(self.gb_aux_hoist_standards)
        self.lb_aux_std_rope.setObjectName(u"lb_aux_std_rope")

        self.grid_gb_aux_hoist_standards.addWidget(self.lb_aux_std_rope, 1, 0, 1, 1)

        self.cb_aux_std_rope = QComboBox(self.gb_aux_hoist_standards)
        self.cb_aux_std_rope.setObjectName(u"cb_aux_std_rope")

        self.grid_gb_aux_hoist_standards.addWidget(self.cb_aux_std_rope, 1, 1, 1, 1)

        self.lb_aux_std_hoist_red = QLabel(self.gb_aux_hoist_standards)
        self.lb_aux_std_hoist_red.setObjectName(u"lb_aux_std_hoist_red")

        self.grid_gb_aux_hoist_standards.addWidget(self.lb_aux_std_hoist_red, 2, 0, 1, 1)

        self.cb_aux_std_hoist_red = QComboBox(self.gb_aux_hoist_standards)
        self.cb_aux_std_hoist_red.setObjectName(u"cb_aux_std_hoist_red")

        self.grid_gb_aux_hoist_standards.addWidget(self.cb_aux_std_hoist_red, 2, 1, 1, 1)

        self.lb_aux_std_hoist_mot = QLabel(self.gb_aux_hoist_standards)
        self.lb_aux_std_hoist_mot.setObjectName(u"lb_aux_std_hoist_mot")

        self.grid_gb_aux_hoist_standards.addWidget(self.lb_aux_std_hoist_mot, 3, 0, 1, 1)

        self.cb_aux_std_hoist_mot = QComboBox(self.gb_aux_hoist_standards)
        self.cb_aux_std_hoist_mot.setObjectName(u"cb_aux_std_hoist_mot")

        self.grid_gb_aux_hoist_standards.addWidget(self.cb_aux_std_hoist_mot, 3, 1, 1, 1)

        self.lb_aux_std_hoist_brake = QLabel(self.gb_aux_hoist_standards)
        self.lb_aux_std_hoist_brake.setObjectName(u"lb_aux_std_hoist_brake")

        self.grid_gb_aux_hoist_standards.addWidget(self.lb_aux_std_hoist_brake, 4, 0, 1, 1)

        self.cb_aux_std_hoist_brake = QComboBox(self.gb_aux_hoist_standards)
        self.cb_aux_std_hoist_brake.setObjectName(u"cb_aux_std_hoist_brake")

        self.grid_gb_aux_hoist_standards.addWidget(self.cb_aux_std_hoist_brake, 4, 1, 1, 1)

        self.grid_gb_aux_hoist_standards.setColumnStretch(0, 2)
        self.grid_gb_aux_hoist_standards.setColumnStretch(1, 1)

        self.verticalLayout_main.addWidget(self.gb_aux_hoist_standards)

        self.tb_crane_standards = QTextBrowser(CraneStandardsForm)
        self.tb_crane_standards.setObjectName(u"tb_crane_standards")

        self.verticalLayout_main.addWidget(self.tb_crane_standards)

        self.verticalLayout_main.setStretch(0, 1)
        self.verticalLayout_main.setStretch(1, 1)
        self.verticalLayout_main.setStretch(2, 1)
        self.verticalLayout_main.setStretch(3, 3)

        self.retranslateUi(CraneStandardsForm)

        QMetaObject.connectSlotsByName(CraneStandardsForm)
    # setupUi

    def retranslateUi(self, CraneStandardsForm):
        CraneStandardsForm.setWindowTitle(QCoreApplication.translate("CraneStandardsForm", u"\u0421\u0442\u0430\u043d\u0434\u0430\u0440\u0442\u044b \u043a\u043e\u043c\u043f\u043e\u043d\u0435\u043d\u0442\u043e\u0432 \u043a\u0440\u0430\u043d\u0430", None))
        self.gb_bridge_standards.setTitle(QCoreApplication.translate("CraneStandardsForm", u"\u041c\u043e\u0441\u0442", None))
        self.lb_std_bridge_red.setText(QCoreApplication.translate("CraneStandardsForm", u"\u0420\u0435\u0434\u0443\u043a\u0442\u043e\u0440 \u043f\u0435\u0440\u0435\u0434\u0432\u0438\u0436\u0435\u043d\u0438\u044f \u043c\u043e\u0441\u0442\u0430", None))
        self.lb_std_bridge_mot.setText(QCoreApplication.translate("CraneStandardsForm", u"\u0414\u0432\u0438\u0433\u0430\u0442\u0435\u043b\u044c \u043f\u0435\u0440\u0435\u0434\u0432\u0438\u0436\u0435\u043d\u0438\u044f \u043c\u043e\u0441\u0442\u0430", None))
        self.gb_main_hoist_standards.setTitle(QCoreApplication.translate("CraneStandardsForm", u"\u0413\u043b\u0430\u0432\u043d\u044b\u0439 \u043f\u043e\u0434\u044a\u0451\u043c", None))
        self.lb_std_hook.setText(QCoreApplication.translate("CraneStandardsForm", u"\u041a\u0440\u044e\u043a \u0433\u043b\u0430\u0432\u043d\u043e\u0433\u043e \u043f\u043e\u0434\u044a\u0451\u043c\u0430", None))
        self.lb_std_rope.setText(QCoreApplication.translate("CraneStandardsForm", u"\u041a\u0430\u043d\u0430\u0442 \u0433\u043b\u0430\u0432\u043d\u043e\u0433\u043e \u043f\u043e\u0434\u044a\u0451\u043c\u0430", None))
        self.lb_std_hoist_red.setText(QCoreApplication.translate("CraneStandardsForm", u"\u0420\u0435\u0434\u0443\u043a\u0442\u043e\u0440 \u0433\u043b\u0430\u0432\u043d\u043e\u0433\u043e \u043f\u043e\u0434\u044a\u0451\u043c\u0430", None))
        self.lb_std_hoist_mot.setText(QCoreApplication.translate("CraneStandardsForm", u"\u0414\u0432\u0438\u0433\u0430\u0442\u0435\u043b\u044c \u0433\u043b\u0430\u0432\u043d\u043e\u0433\u043e \u043f\u043e\u0434\u044a\u0451\u043c\u0430", None))
        self.lb_std_hoist_brake.setText(QCoreApplication.translate("CraneStandardsForm", u"\u0422\u043e\u0440\u043c\u043e\u0437 \u0433\u043b\u0430\u0432\u043d\u043e\u0433\u043e \u043f\u043e\u0434\u044a\u0451\u043c\u0430", None))
        self.gb_aux_hoist_standards.setTitle(QCoreApplication.translate("CraneStandardsForm", u"\u0412\u0441\u043f\u043e\u043c\u043e\u0433\u0430\u0442\u0435\u043b\u044c\u043d\u044b\u0439 \u043f\u043e\u0434\u044a\u0451\u043c", None))
        self.lb_aux_std_hook.setText(QCoreApplication.translate("CraneStandardsForm", u"\u041a\u0440\u044e\u043a \u0432\u0441\u043f\u043e\u043c\u043e\u0433\u0430\u0442\u0435\u043b\u044c\u043d\u043e\u0433\u043e \u043f\u043e\u0434\u044a\u0451\u043c\u0430", None))
        self.lb_aux_std_rope.setText(QCoreApplication.translate("CraneStandardsForm", u"\u041a\u0430\u043d\u0430\u0442 \u0432\u0441\u043f\u043e\u043c\u043e\u0433\u0430\u0442\u0435\u043b\u044c\u043d\u043e\u0433\u043e \u043f\u043e\u0434\u044a\u0451\u043c\u0430", None))
        self.lb_aux_std_hoist_red.setText(QCoreApplication.translate("CraneStandardsForm", u"\u0420\u0435\u0434\u0443\u043a\u0442\u043e\u0440 \u0432\u0441\u043f\u043e\u043c\u043e\u0433\u0430\u0442\u0435\u043b\u044c\u043d\u043e\u0433\u043e \u043f\u043e\u0434\u044a\u0451\u043c\u0430", None))
        self.lb_aux_std_hoist_mot.setText(QCoreApplication.translate("CraneStandardsForm", u"\u0414\u0432\u0438\u0433\u0430\u0442\u0435\u043b\u044c \u0432\u0441\u043f\u043e\u043c\u043e\u0433\u0430\u0442\u0435\u043b\u044c\u043d\u043e\u0433\u043e \u043f\u043e\u0434\u044a\u0451\u043c\u0430", None))
        self.lb_aux_std_hoist_brake.setText(QCoreApplication.translate("CraneStandardsForm", u"\u0422\u043e\u0440\u043c\u043e\u0437 \u0432\u0441\u043f\u043e\u043c\u043e\u0433\u0430\u0442\u0435\u043b\u044c\u043d\u043e\u0433\u043e \u043f\u043e\u0434\u044a\u0451\u043c\u0430", None))
    # retranslateUi

