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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDoubleSpinBox,
    QGridLayout, QGroupBox, QLabel, QScrollArea,
    QSizePolicy, QSpinBox, QVBoxLayout, QWidget)

class Ui_AdditionalParametersForm(object):
    def setupUi(self, AdditionalParametersForm):
        if not AdditionalParametersForm.objectName():
            AdditionalParametersForm.setObjectName(u"AdditionalParametersForm")
        AdditionalParametersForm.resize(494, 886)
        self.verticalLayout_main = QVBoxLayout(AdditionalParametersForm)
        self.verticalLayout_main.setObjectName(u"verticalLayout_main")
        self.scrollArea_parameters = QScrollArea(AdditionalParametersForm)
        self.scrollArea_parameters.setObjectName(u"scrollArea_parameters")
        self.scrollArea_parameters.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 474, 866))
        self.verticalLayout_parameters = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_parameters.setObjectName(u"verticalLayout_parameters")
        self.gb_bridge_parameters = QGroupBox(self.scrollAreaWidgetContents)
        self.gb_bridge_parameters.setObjectName(u"gb_bridge_parameters")
        self.grid_gb_bridge_parameters = QGridLayout(self.gb_bridge_parameters)
        self.grid_gb_bridge_parameters.setObjectName(u"grid_gb_bridge_parameters")
        self.lb_qnt_bridge_wheel = QLabel(self.gb_bridge_parameters)
        self.lb_qnt_bridge_wheel.setObjectName(u"lb_qnt_bridge_wheel")

        self.grid_gb_bridge_parameters.addWidget(self.lb_qnt_bridge_wheel, 0, 0, 1, 1)

        self.cb_qnt_bridge_wheel = QComboBox(self.gb_bridge_parameters)
        self.cb_qnt_bridge_wheel.addItem("")
        self.cb_qnt_bridge_wheel.addItem("")
        self.cb_qnt_bridge_wheel.addItem("")
        self.cb_qnt_bridge_wheel.setObjectName(u"cb_qnt_bridge_wheel")

        self.grid_gb_bridge_parameters.addWidget(self.cb_qnt_bridge_wheel, 0, 1, 1, 1)

        self.lb_qnt_bridge_drive = QLabel(self.gb_bridge_parameters)
        self.lb_qnt_bridge_drive.setObjectName(u"lb_qnt_bridge_drive")

        self.grid_gb_bridge_parameters.addWidget(self.lb_qnt_bridge_drive, 1, 0, 1, 1)

        self.cb_qnt_bridge_drive = QComboBox(self.gb_bridge_parameters)
        self.cb_qnt_bridge_drive.addItem("")
        self.cb_qnt_bridge_drive.addItem("")
        self.cb_qnt_bridge_drive.addItem("")
        self.cb_qnt_bridge_drive.setObjectName(u"cb_qnt_bridge_drive")

        self.grid_gb_bridge_parameters.addWidget(self.cb_qnt_bridge_drive, 1, 1, 1, 1)

        self.grid_gb_bridge_parameters.setColumnStretch(0, 4)
        self.grid_gb_bridge_parameters.setColumnStretch(1, 1)

        self.verticalLayout_parameters.addWidget(self.gb_bridge_parameters)

        self.gb_main_hoist = QGroupBox(self.scrollAreaWidgetContents)
        self.gb_main_hoist.setObjectName(u"gb_main_hoist")
        self.grid_gb_main_hoist = QGridLayout(self.gb_main_hoist)
        self.grid_gb_main_hoist.setObjectName(u"grid_gb_main_hoist")
        self.lb_n_ropes = QLabel(self.gb_main_hoist)
        self.lb_n_ropes.setObjectName(u"lb_n_ropes")

        self.grid_gb_main_hoist.addWidget(self.lb_n_ropes, 0, 0, 1, 1)

        self.sb_n_ropes = QSpinBox(self.gb_main_hoist)
        self.sb_n_ropes.setObjectName(u"sb_n_ropes")
        self.sb_n_ropes.setMinimum(0)
        self.sb_n_ropes.setMaximum(36)

        self.grid_gb_main_hoist.addWidget(self.sb_n_ropes, 0, 1, 1, 1)

        self.lb_n_drum = QLabel(self.gb_main_hoist)
        self.lb_n_drum.setObjectName(u"lb_n_drum")

        self.grid_gb_main_hoist.addWidget(self.lb_n_drum, 1, 0, 1, 1)

        self.sb_n_drum = QSpinBox(self.gb_main_hoist)
        self.sb_n_drum.setObjectName(u"sb_n_drum")
        self.sb_n_drum.setMinimum(0)
        self.sb_n_drum.setMaximum(2147483647)

        self.grid_gb_main_hoist.addWidget(self.sb_n_drum, 1, 1, 1, 1)

        self.lb_qnt_drums = QLabel(self.gb_main_hoist)
        self.lb_qnt_drums.setObjectName(u"lb_qnt_drums")

        self.grid_gb_main_hoist.addWidget(self.lb_qnt_drums, 2, 0, 1, 1)

        self.sb_qnt_drums = QSpinBox(self.gb_main_hoist)
        self.sb_qnt_drums.setObjectName(u"sb_qnt_drums")
        self.sb_qnt_drums.setMinimum(0)
        self.sb_qnt_drums.setMaximum(2147483647)

        self.grid_gb_main_hoist.addWidget(self.sb_qnt_drums, 2, 1, 1, 1)

        self.lb_qnt_red = QLabel(self.gb_main_hoist)
        self.lb_qnt_red.setObjectName(u"lb_qnt_red")

        self.grid_gb_main_hoist.addWidget(self.lb_qnt_red, 3, 0, 1, 1)

        self.sb_qnt_red = QSpinBox(self.gb_main_hoist)
        self.sb_qnt_red.setObjectName(u"sb_qnt_red")
        self.sb_qnt_red.setMinimum(0)
        self.sb_qnt_red.setMaximum(2147483647)

        self.grid_gb_main_hoist.addWidget(self.sb_qnt_red, 3, 1, 1, 1)

        self.lb_qnt_mot = QLabel(self.gb_main_hoist)
        self.lb_qnt_mot.setObjectName(u"lb_qnt_mot")

        self.grid_gb_main_hoist.addWidget(self.lb_qnt_mot, 4, 0, 1, 1)

        self.sb_qnt_mot = QSpinBox(self.gb_main_hoist)
        self.sb_qnt_mot.setObjectName(u"sb_qnt_mot")
        self.sb_qnt_mot.setMinimum(0)
        self.sb_qnt_mot.setMaximum(2147483647)

        self.grid_gb_main_hoist.addWidget(self.sb_qnt_mot, 4, 1, 1, 1)

        self.lb_qnt_brake = QLabel(self.gb_main_hoist)
        self.lb_qnt_brake.setObjectName(u"lb_qnt_brake")

        self.grid_gb_main_hoist.addWidget(self.lb_qnt_brake, 5, 0, 1, 1)

        self.sb_qnt_brake = QSpinBox(self.gb_main_hoist)
        self.sb_qnt_brake.setObjectName(u"sb_qnt_brake")
        self.sb_qnt_brake.setMinimum(0)
        self.sb_qnt_brake.setMaximum(2147483647)

        self.grid_gb_main_hoist.addWidget(self.sb_qnt_brake, 5, 1, 1, 1)

        self.lb_qnt_hooks = QLabel(self.gb_main_hoist)
        self.lb_qnt_hooks.setObjectName(u"lb_qnt_hooks")

        self.grid_gb_main_hoist.addWidget(self.lb_qnt_hooks, 6, 0, 1, 1)

        self.sb_qnt_hooks = QSpinBox(self.gb_main_hoist)
        self.sb_qnt_hooks.setObjectName(u"sb_qnt_hooks")
        self.sb_qnt_hooks.setMinimum(0)
        self.sb_qnt_hooks.setMaximum(2147483647)

        self.grid_gb_main_hoist.addWidget(self.sb_qnt_hooks, 6, 1, 1, 1)

        self.lb_drum_diam = QLabel(self.gb_main_hoist)
        self.lb_drum_diam.setObjectName(u"lb_drum_diam")

        self.grid_gb_main_hoist.addWidget(self.lb_drum_diam, 7, 0, 1, 1)

        self.cb_drum_diam = QComboBox(self.gb_main_hoist)
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.addItem("")
        self.cb_drum_diam.setObjectName(u"cb_drum_diam")

        self.grid_gb_main_hoist.addWidget(self.cb_drum_diam, 7, 1, 1, 1)

        self.lb_gripperty = QLabel(self.gb_main_hoist)
        self.lb_gripperty.setObjectName(u"lb_gripperty")

        self.grid_gb_main_hoist.addWidget(self.lb_gripperty, 8, 0, 1, 1)

        self.cb_gripperty = QCheckBox(self.gb_main_hoist)
        self.cb_gripperty.setObjectName(u"cb_gripperty")

        self.grid_gb_main_hoist.addWidget(self.cb_gripperty, 8, 1, 1, 1)

        self.grid_gb_main_hoist.setColumnStretch(0, 4)
        self.grid_gb_main_hoist.setColumnStretch(1, 1)

        self.verticalLayout_parameters.addWidget(self.gb_main_hoist)

        self.gb_aux_hoist = QGroupBox(self.scrollAreaWidgetContents)
        self.gb_aux_hoist.setObjectName(u"gb_aux_hoist")
        self.grid_gb_aux_hoist = QGridLayout(self.gb_aux_hoist)
        self.grid_gb_aux_hoist.setObjectName(u"grid_gb_aux_hoist")
        self.lb_aux_n_ropes = QLabel(self.gb_aux_hoist)
        self.lb_aux_n_ropes.setObjectName(u"lb_aux_n_ropes")

        self.grid_gb_aux_hoist.addWidget(self.lb_aux_n_ropes, 0, 0, 1, 1)

        self.sb_aux_n_ropes = QSpinBox(self.gb_aux_hoist)
        self.sb_aux_n_ropes.setObjectName(u"sb_aux_n_ropes")
        self.sb_aux_n_ropes.setMinimum(0)
        self.sb_aux_n_ropes.setMaximum(36)

        self.grid_gb_aux_hoist.addWidget(self.sb_aux_n_ropes, 0, 1, 1, 1)

        self.lb_aux_n_drum = QLabel(self.gb_aux_hoist)
        self.lb_aux_n_drum.setObjectName(u"lb_aux_n_drum")

        self.grid_gb_aux_hoist.addWidget(self.lb_aux_n_drum, 1, 0, 1, 1)

        self.sb_aux_n_drum = QSpinBox(self.gb_aux_hoist)
        self.sb_aux_n_drum.setObjectName(u"sb_aux_n_drum")
        self.sb_aux_n_drum.setMinimum(0)
        self.sb_aux_n_drum.setMaximum(2147483647)

        self.grid_gb_aux_hoist.addWidget(self.sb_aux_n_drum, 1, 1, 1, 1)

        self.lb_aux_qnt_drums = QLabel(self.gb_aux_hoist)
        self.lb_aux_qnt_drums.setObjectName(u"lb_aux_qnt_drums")

        self.grid_gb_aux_hoist.addWidget(self.lb_aux_qnt_drums, 2, 0, 1, 1)

        self.sb_aux_qnt_drums = QSpinBox(self.gb_aux_hoist)
        self.sb_aux_qnt_drums.setObjectName(u"sb_aux_qnt_drums")
        self.sb_aux_qnt_drums.setMinimum(0)
        self.sb_aux_qnt_drums.setMaximum(2147483647)

        self.grid_gb_aux_hoist.addWidget(self.sb_aux_qnt_drums, 2, 1, 1, 1)

        self.lb_aux_qnt_red = QLabel(self.gb_aux_hoist)
        self.lb_aux_qnt_red.setObjectName(u"lb_aux_qnt_red")

        self.grid_gb_aux_hoist.addWidget(self.lb_aux_qnt_red, 3, 0, 1, 1)

        self.sb_aux_qnt_red = QSpinBox(self.gb_aux_hoist)
        self.sb_aux_qnt_red.setObjectName(u"sb_aux_qnt_red")
        self.sb_aux_qnt_red.setMinimum(0)
        self.sb_aux_qnt_red.setMaximum(2147483647)

        self.grid_gb_aux_hoist.addWidget(self.sb_aux_qnt_red, 3, 1, 1, 1)

        self.lb_aux_qnt_mot = QLabel(self.gb_aux_hoist)
        self.lb_aux_qnt_mot.setObjectName(u"lb_aux_qnt_mot")

        self.grid_gb_aux_hoist.addWidget(self.lb_aux_qnt_mot, 4, 0, 1, 1)

        self.sb_aux_qnt_mot = QSpinBox(self.gb_aux_hoist)
        self.sb_aux_qnt_mot.setObjectName(u"sb_aux_qnt_mot")
        self.sb_aux_qnt_mot.setMinimum(0)
        self.sb_aux_qnt_mot.setMaximum(2147483647)

        self.grid_gb_aux_hoist.addWidget(self.sb_aux_qnt_mot, 4, 1, 1, 1)

        self.lb_aux_qnt_brake = QLabel(self.gb_aux_hoist)
        self.lb_aux_qnt_brake.setObjectName(u"lb_aux_qnt_brake")

        self.grid_gb_aux_hoist.addWidget(self.lb_aux_qnt_brake, 5, 0, 1, 1)

        self.sb_aux_qnt_brake = QSpinBox(self.gb_aux_hoist)
        self.sb_aux_qnt_brake.setObjectName(u"sb_aux_qnt_brake")
        self.sb_aux_qnt_brake.setMinimum(0)
        self.sb_aux_qnt_brake.setMaximum(2147483647)

        self.grid_gb_aux_hoist.addWidget(self.sb_aux_qnt_brake, 5, 1, 1, 1)

        self.lb_aux_qnt_hooks = QLabel(self.gb_aux_hoist)
        self.lb_aux_qnt_hooks.setObjectName(u"lb_aux_qnt_hooks")

        self.grid_gb_aux_hoist.addWidget(self.lb_aux_qnt_hooks, 6, 0, 1, 1)

        self.sb_aux_qnt_hooks = QSpinBox(self.gb_aux_hoist)
        self.sb_aux_qnt_hooks.setObjectName(u"sb_aux_qnt_hooks")
        self.sb_aux_qnt_hooks.setMinimum(0)
        self.sb_aux_qnt_hooks.setMaximum(2147483647)

        self.grid_gb_aux_hoist.addWidget(self.sb_aux_qnt_hooks, 6, 1, 1, 1)

        self.lb_aux_drum_diam = QLabel(self.gb_aux_hoist)
        self.lb_aux_drum_diam.setObjectName(u"lb_aux_drum_diam")

        self.grid_gb_aux_hoist.addWidget(self.lb_aux_drum_diam, 7, 0, 1, 1)

        self.cb_aux_drum_diam = QComboBox(self.gb_aux_hoist)
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.addItem("")
        self.cb_aux_drum_diam.setObjectName(u"cb_aux_drum_diam")

        self.grid_gb_aux_hoist.addWidget(self.cb_aux_drum_diam, 7, 1, 1, 1)

        self.lb_aux_gripperty = QLabel(self.gb_aux_hoist)
        self.lb_aux_gripperty.setObjectName(u"lb_aux_gripperty")

        self.grid_gb_aux_hoist.addWidget(self.lb_aux_gripperty, 8, 0, 1, 1)

        self.cb_aux_gripperty = QCheckBox(self.gb_aux_hoist)
        self.cb_aux_gripperty.setObjectName(u"cb_aux_gripperty")

        self.grid_gb_aux_hoist.addWidget(self.cb_aux_gripperty, 8, 1, 1, 1)

        self.lb_is_aux_trolley = QLabel(self.gb_aux_hoist)
        self.lb_is_aux_trolley.setObjectName(u"lb_is_aux_trolley")

        self.grid_gb_aux_hoist.addWidget(self.lb_is_aux_trolley, 9, 0, 1, 1)

        self.cb_is_aux_trolley = QCheckBox(self.gb_aux_hoist)
        self.cb_is_aux_trolley.setObjectName(u"cb_is_aux_trolley")

        self.grid_gb_aux_hoist.addWidget(self.cb_is_aux_trolley, 9, 1, 1, 1)

        self.lb_aux_trolley_speed = QLabel(self.gb_aux_hoist)
        self.lb_aux_trolley_speed.setObjectName(u"lb_aux_trolley_speed")

        self.grid_gb_aux_hoist.addWidget(self.lb_aux_trolley_speed, 10, 0, 1, 1)

        self.dsb_aux_trolley_speed = QDoubleSpinBox(self.gb_aux_hoist)
        self.dsb_aux_trolley_speed.setObjectName(u"dsb_aux_trolley_speed")
        self.dsb_aux_trolley_speed.setDecimals(2)
        self.dsb_aux_trolley_speed.setMinimum(0.000000000000000)
        self.dsb_aux_trolley_speed.setMaximum(150.000000000000000)

        self.grid_gb_aux_hoist.addWidget(self.dsb_aux_trolley_speed, 10, 1, 1, 1)

        self.lb_aux_qnt_trolley_wheel = QLabel(self.gb_aux_hoist)
        self.lb_aux_qnt_trolley_wheel.setObjectName(u"lb_aux_qnt_trolley_wheel")

        self.grid_gb_aux_hoist.addWidget(self.lb_aux_qnt_trolley_wheel, 11, 0, 1, 1)

        self.cb_aux_qnt_trolley_wheel = QComboBox(self.gb_aux_hoist)
        self.cb_aux_qnt_trolley_wheel.addItem("")
        self.cb_aux_qnt_trolley_wheel.addItem("")
        self.cb_aux_qnt_trolley_wheel.setObjectName(u"cb_aux_qnt_trolley_wheel")

        self.grid_gb_aux_hoist.addWidget(self.cb_aux_qnt_trolley_wheel, 11, 1, 1, 1)

        self.lb_aux_qnt_trolley_drive = QLabel(self.gb_aux_hoist)
        self.lb_aux_qnt_trolley_drive.setObjectName(u"lb_aux_qnt_trolley_drive")

        self.grid_gb_aux_hoist.addWidget(self.lb_aux_qnt_trolley_drive, 12, 0, 1, 1)

        self.cb_aux_qnt_trolley_drive = QComboBox(self.gb_aux_hoist)
        self.cb_aux_qnt_trolley_drive.addItem("")
        self.cb_aux_qnt_trolley_drive.addItem("")
        self.cb_aux_qnt_trolley_drive.setObjectName(u"cb_aux_qnt_trolley_drive")

        self.grid_gb_aux_hoist.addWidget(self.cb_aux_qnt_trolley_drive, 12, 1, 1, 1)

        self.lb_aux_trolley_mod = QLabel(self.gb_aux_hoist)
        self.lb_aux_trolley_mod.setObjectName(u"lb_aux_trolley_mod")

        self.grid_gb_aux_hoist.addWidget(self.lb_aux_trolley_mod, 13, 0, 1, 1)

        self.sb_aux_trolley_mod = QSpinBox(self.gb_aux_hoist)
        self.sb_aux_trolley_mod.setObjectName(u"sb_aux_trolley_mod")
        self.sb_aux_trolley_mod.setMinimum(0)
        self.sb_aux_trolley_mod.setMaximum(8)

        self.grid_gb_aux_hoist.addWidget(self.sb_aux_trolley_mod, 13, 1, 1, 1)

        self.grid_gb_aux_hoist.setColumnStretch(0, 4)
        self.grid_gb_aux_hoist.setColumnStretch(1, 1)

        self.verticalLayout_parameters.addWidget(self.gb_aux_hoist)

        self.gb_trolley_parameters = QGroupBox(self.scrollAreaWidgetContents)
        self.gb_trolley_parameters.setObjectName(u"gb_trolley_parameters")
        self.grid_gb_trolley_parameters = QGridLayout(self.gb_trolley_parameters)
        self.grid_gb_trolley_parameters.setObjectName(u"grid_gb_trolley_parameters")
        self.lb_qnt_trolley_wheel = QLabel(self.gb_trolley_parameters)
        self.lb_qnt_trolley_wheel.setObjectName(u"lb_qnt_trolley_wheel")

        self.grid_gb_trolley_parameters.addWidget(self.lb_qnt_trolley_wheel, 0, 0, 1, 1)

        self.cb_qnt_trolley_wheel = QComboBox(self.gb_trolley_parameters)
        self.cb_qnt_trolley_wheel.addItem("")
        self.cb_qnt_trolley_wheel.addItem("")
        self.cb_qnt_trolley_wheel.setObjectName(u"cb_qnt_trolley_wheel")

        self.grid_gb_trolley_parameters.addWidget(self.cb_qnt_trolley_wheel, 0, 1, 1, 1)

        self.lb_qnt_trolley_drive = QLabel(self.gb_trolley_parameters)
        self.lb_qnt_trolley_drive.setObjectName(u"lb_qnt_trolley_drive")

        self.grid_gb_trolley_parameters.addWidget(self.lb_qnt_trolley_drive, 1, 0, 1, 1)

        self.cb_qnt_trolley_drive = QComboBox(self.gb_trolley_parameters)
        self.cb_qnt_trolley_drive.addItem("")
        self.cb_qnt_trolley_drive.addItem("")
        self.cb_qnt_trolley_drive.setObjectName(u"cb_qnt_trolley_drive")

        self.grid_gb_trolley_parameters.addWidget(self.cb_qnt_trolley_drive, 1, 1, 1, 1)

        self.lb_trolley_rail = QLabel(self.gb_trolley_parameters)
        self.lb_trolley_rail.setObjectName(u"lb_trolley_rail")

        self.grid_gb_trolley_parameters.addWidget(self.lb_trolley_rail, 2, 0, 1, 1)

        self.cb_trolley_rail = QComboBox(self.gb_trolley_parameters)
        self.cb_trolley_rail.setObjectName(u"cb_trolley_rail")

        self.grid_gb_trolley_parameters.addWidget(self.cb_trolley_rail, 2, 1, 1, 1)

        self.grid_gb_trolley_parameters.setColumnStretch(0, 4)
        self.grid_gb_trolley_parameters.setColumnStretch(1, 1)

        self.verticalLayout_parameters.addWidget(self.gb_trolley_parameters)

        self.scrollArea_parameters.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_main.addWidget(self.scrollArea_parameters)


        self.retranslateUi(AdditionalParametersForm)

        QMetaObject.connectSlotsByName(AdditionalParametersForm)
    # setupUi

    def retranslateUi(self, AdditionalParametersForm):
        AdditionalParametersForm.setWindowTitle(QCoreApplication.translate("AdditionalParametersForm", u"\u041f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b \u043a\u043e\u043c\u043f\u043e\u043d\u0435\u043d\u0442\u043e\u0432 \u043a\u0440\u0430\u043d\u0430", None))
        self.gb_bridge_parameters.setTitle(QCoreApplication.translate("AdditionalParametersForm", u"\u041f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b \u043c\u043e\u0441\u0442\u0430", None))
        self.lb_qnt_bridge_wheel.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u043a\u043e\u043b\u0451\u0441 \u043c\u043e\u0441\u0442\u0430", None))
        self.cb_qnt_bridge_wheel.setItemText(0, QCoreApplication.translate("AdditionalParametersForm", u"4", None))
        self.cb_qnt_bridge_wheel.setItemText(1, QCoreApplication.translate("AdditionalParametersForm", u"8", None))
        self.cb_qnt_bridge_wheel.setItemText(2, QCoreApplication.translate("AdditionalParametersForm", u"16", None))

        self.lb_qnt_bridge_drive.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u043f\u0440\u0438\u0432\u043e\u0434\u043e\u0432 \u043c\u043e\u0441\u0442\u0430", None))
        self.cb_qnt_bridge_drive.setItemText(0, QCoreApplication.translate("AdditionalParametersForm", u"2", None))
        self.cb_qnt_bridge_drive.setItemText(1, QCoreApplication.translate("AdditionalParametersForm", u"4", None))
        self.cb_qnt_bridge_drive.setItemText(2, QCoreApplication.translate("AdditionalParametersForm", u"8", None))

        self.gb_main_hoist.setTitle(QCoreApplication.translate("AdditionalParametersForm", u"\u041f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b \u0433\u043b\u0430\u0432\u043d\u043e\u0439 \u043b\u0435\u0431\u0451\u0434\u043a\u0438", None))
        self.lb_n_ropes.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0412\u0435\u0442\u0432\u0438 \u043a\u0430\u043d\u0430\u0442\u0430 \u043d\u0430 \u043a\u0440\u044e\u043a\u043e\u0432\u043e\u0439 \u043f\u043e\u0434\u0432\u0435\u0441\u043a\u0435", None))
#if QT_CONFIG(tooltip)
        self.sb_n_ropes.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane: 1\u202636; 0 \u043e\u0437\u043d\u0430\u0447\u0430\u0435\u0442 \u00ab\u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u043e\u00bb.", None))
#endif // QT_CONFIG(tooltip)
        self.sb_n_ropes.setSpecialValueText(QCoreApplication.translate("AdditionalParametersForm", u"\u2014 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u043e \u2014", None))
        self.lb_n_drum.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0412\u0435\u0442\u0432\u0438 \u043a\u0430\u043d\u0430\u0442\u0430 \u043d\u0430 \u0431\u0430\u0440\u0430\u0431\u0430\u043d\u0435", None))
#if QT_CONFIG(tooltip)
        self.sb_n_drum.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u0442 \u0446\u0435\u043b\u043e\u0435 \u0447\u0438\u0441\u043b\u043e; \u0434\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u0430\u044f \u0432\u0435\u0440\u0445\u043d\u044f\u044f \u0433\u0440\u0430\u043d\u0438\u0446\u0430 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u0430.", None))
#endif // QT_CONFIG(tooltip)
        self.lb_qnt_drums.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u0431\u0430\u0440\u0430\u0431\u0430\u043d\u043e\u0432", None))
#if QT_CONFIG(tooltip)
        self.sb_qnt_drums.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u0442 \u0446\u0435\u043b\u043e\u0435 \u0447\u0438\u0441\u043b\u043e; \u0434\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u0430\u044f \u0432\u0435\u0440\u0445\u043d\u044f\u044f \u0433\u0440\u0430\u043d\u0438\u0446\u0430 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u0430.", None))
#endif // QT_CONFIG(tooltip)
        self.lb_qnt_red.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u0440\u0435\u0434\u0443\u043a\u0442\u043e\u0440\u043e\u0432", None))
#if QT_CONFIG(tooltip)
        self.sb_qnt_red.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u0442 \u0446\u0435\u043b\u043e\u0435 \u0447\u0438\u0441\u043b\u043e; \u0434\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u0430\u044f \u0432\u0435\u0440\u0445\u043d\u044f\u044f \u0433\u0440\u0430\u043d\u0438\u0446\u0430 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u0430.", None))
#endif // QT_CONFIG(tooltip)
        self.lb_qnt_mot.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u0434\u0432\u0438\u0433\u0430\u0442\u0435\u043b\u0435\u0439", None))
#if QT_CONFIG(tooltip)
        self.sb_qnt_mot.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u0442 \u0446\u0435\u043b\u043e\u0435 \u0447\u0438\u0441\u043b\u043e; \u0434\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u0430\u044f \u0432\u0435\u0440\u0445\u043d\u044f\u044f \u0433\u0440\u0430\u043d\u0438\u0446\u0430 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u0430.", None))
#endif // QT_CONFIG(tooltip)
        self.lb_qnt_brake.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u0442\u043e\u0440\u043c\u043e\u0437\u043e\u0432", None))
#if QT_CONFIG(tooltip)
        self.sb_qnt_brake.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u0442 \u0446\u0435\u043b\u043e\u0435 \u0447\u0438\u0441\u043b\u043e; \u0434\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u0430\u044f \u0432\u0435\u0440\u0445\u043d\u044f\u044f \u0433\u0440\u0430\u043d\u0438\u0446\u0430 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u0430.", None))
#endif // QT_CONFIG(tooltip)
        self.lb_qnt_hooks.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u043a\u0440\u044e\u043a\u043e\u0432", None))
#if QT_CONFIG(tooltip)
        self.sb_qnt_hooks.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u0442 \u0446\u0435\u043b\u043e\u0435 \u0447\u0438\u0441\u043b\u043e; \u0434\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u0430\u044f \u0432\u0435\u0440\u0445\u043d\u044f\u044f \u0433\u0440\u0430\u043d\u0438\u0446\u0430 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u0430.", None))
#endif // QT_CONFIG(tooltip)
        self.lb_drum_diam.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0414\u0438\u0430\u043c\u0435\u0442\u0440 \u0431\u0430\u0440\u0430\u0431\u0430\u043d\u0430, \u043c\u043c", None))
        self.cb_drum_diam.setItemText(0, QCoreApplication.translate("AdditionalParametersForm", u"159", None))
        self.cb_drum_diam.setItemText(1, QCoreApplication.translate("AdditionalParametersForm", u"254", None))
        self.cb_drum_diam.setItemText(2, QCoreApplication.translate("AdditionalParametersForm", u"273", None))
        self.cb_drum_diam.setItemText(3, QCoreApplication.translate("AdditionalParametersForm", u"325", None))
        self.cb_drum_diam.setItemText(4, QCoreApplication.translate("AdditionalParametersForm", u"385", None))
        self.cb_drum_diam.setItemText(5, QCoreApplication.translate("AdditionalParametersForm", u"404", None))
        self.cb_drum_diam.setItemText(6, QCoreApplication.translate("AdditionalParametersForm", u"426", None))
        self.cb_drum_diam.setItemText(7, QCoreApplication.translate("AdditionalParametersForm", u"510", None))
        self.cb_drum_diam.setItemText(8, QCoreApplication.translate("AdditionalParametersForm", u"530", None))
        self.cb_drum_diam.setItemText(9, QCoreApplication.translate("AdditionalParametersForm", u"550", None))
        self.cb_drum_diam.setItemText(10, QCoreApplication.translate("AdditionalParametersForm", u"610", None))
        self.cb_drum_diam.setItemText(11, QCoreApplication.translate("AdditionalParametersForm", u"630", None))
        self.cb_drum_diam.setItemText(12, QCoreApplication.translate("AdditionalParametersForm", u"650", None))
        self.cb_drum_diam.setItemText(13, QCoreApplication.translate("AdditionalParametersForm", u"700", None))
        self.cb_drum_diam.setItemText(14, QCoreApplication.translate("AdditionalParametersForm", u"750", None))
        self.cb_drum_diam.setItemText(15, QCoreApplication.translate("AdditionalParametersForm", u"800", None))
        self.cb_drum_diam.setItemText(16, QCoreApplication.translate("AdditionalParametersForm", u"850", None))
        self.cb_drum_diam.setItemText(17, QCoreApplication.translate("AdditionalParametersForm", u"900", None))
        self.cb_drum_diam.setItemText(18, QCoreApplication.translate("AdditionalParametersForm", u"950", None))
        self.cb_drum_diam.setItemText(19, QCoreApplication.translate("AdditionalParametersForm", u"1000", None))
        self.cb_drum_diam.setItemText(20, QCoreApplication.translate("AdditionalParametersForm", u"1065", None))
        self.cb_drum_diam.setItemText(21, QCoreApplication.translate("AdditionalParametersForm", u"1250", None))
        self.cb_drum_diam.setItemText(22, QCoreApplication.translate("AdditionalParametersForm", u"1300", None))
        self.cb_drum_diam.setItemText(23, QCoreApplication.translate("AdditionalParametersForm", u"1400", None))
        self.cb_drum_diam.setItemText(24, QCoreApplication.translate("AdditionalParametersForm", u"1500", None))
        self.cb_drum_diam.setItemText(25, QCoreApplication.translate("AdditionalParametersForm", u"1600", None))

        self.lb_gripperty.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0413\u0440\u0435\u0439\u0444\u0435\u0440\u043d\u044b\u0439 \u043f\u043e\u0434\u044a\u0451\u043c", None))
        self.gb_aux_hoist.setTitle(QCoreApplication.translate("AdditionalParametersForm", u"\u041f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b \u0432\u0441\u043f\u043e\u043c\u043e\u0433\u0430\u0442\u0435\u043b\u044c\u043d\u043e\u0439 \u043b\u0435\u0431\u0451\u0434\u043a\u0438", None))
        self.lb_aux_n_ropes.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0412\u0435\u0442\u0432\u0438 \u043a\u0430\u043d\u0430\u0442\u0430 \u043d\u0430 \u043a\u0440\u044e\u043a\u043e\u0432\u043e\u0439 \u043f\u043e\u0434\u0432\u0435\u0441\u043a\u0435", None))
#if QT_CONFIG(tooltip)
        self.sb_aux_n_ropes.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane: 1\u202636; 0 \u043e\u0437\u043d\u0430\u0447\u0430\u0435\u0442 \u00ab\u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u043e\u00bb.", None))
#endif // QT_CONFIG(tooltip)
        self.sb_aux_n_ropes.setSpecialValueText(QCoreApplication.translate("AdditionalParametersForm", u"\u2014 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u043e \u2014", None))
        self.lb_aux_n_drum.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0412\u0435\u0442\u0432\u0438 \u043a\u0430\u043d\u0430\u0442\u0430 \u043d\u0430 \u0431\u0430\u0440\u0430\u0431\u0430\u043d\u0435", None))
#if QT_CONFIG(tooltip)
        self.sb_aux_n_drum.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u0442 \u0446\u0435\u043b\u043e\u0435 \u0447\u0438\u0441\u043b\u043e; \u0434\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u0430\u044f \u0432\u0435\u0440\u0445\u043d\u044f\u044f \u0433\u0440\u0430\u043d\u0438\u0446\u0430 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u0430.", None))
#endif // QT_CONFIG(tooltip)
        self.lb_aux_qnt_drums.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u0431\u0430\u0440\u0430\u0431\u0430\u043d\u043e\u0432", None))
#if QT_CONFIG(tooltip)
        self.sb_aux_qnt_drums.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u0442 \u0446\u0435\u043b\u043e\u0435 \u0447\u0438\u0441\u043b\u043e; \u0434\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u0430\u044f \u0432\u0435\u0440\u0445\u043d\u044f\u044f \u0433\u0440\u0430\u043d\u0438\u0446\u0430 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u0430.", None))
#endif // QT_CONFIG(tooltip)
        self.lb_aux_qnt_red.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u0440\u0435\u0434\u0443\u043a\u0442\u043e\u0440\u043e\u0432", None))
#if QT_CONFIG(tooltip)
        self.sb_aux_qnt_red.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u0442 \u0446\u0435\u043b\u043e\u0435 \u0447\u0438\u0441\u043b\u043e; \u0434\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u0430\u044f \u0432\u0435\u0440\u0445\u043d\u044f\u044f \u0433\u0440\u0430\u043d\u0438\u0446\u0430 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u0430.", None))
#endif // QT_CONFIG(tooltip)
        self.lb_aux_qnt_mot.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u0434\u0432\u0438\u0433\u0430\u0442\u0435\u043b\u0435\u0439", None))
#if QT_CONFIG(tooltip)
        self.sb_aux_qnt_mot.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u0442 \u0446\u0435\u043b\u043e\u0435 \u0447\u0438\u0441\u043b\u043e; \u0434\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u0430\u044f \u0432\u0435\u0440\u0445\u043d\u044f\u044f \u0433\u0440\u0430\u043d\u0438\u0446\u0430 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u0430.", None))
#endif // QT_CONFIG(tooltip)
        self.lb_aux_qnt_brake.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u0442\u043e\u0440\u043c\u043e\u0437\u043e\u0432", None))
#if QT_CONFIG(tooltip)
        self.sb_aux_qnt_brake.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u0442 \u0446\u0435\u043b\u043e\u0435 \u0447\u0438\u0441\u043b\u043e; \u0434\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u0430\u044f \u0432\u0435\u0440\u0445\u043d\u044f\u044f \u0433\u0440\u0430\u043d\u0438\u0446\u0430 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u0430.", None))
#endif // QT_CONFIG(tooltip)
        self.lb_aux_qnt_hooks.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u043a\u0440\u044e\u043a\u043e\u0432", None))
#if QT_CONFIG(tooltip)
        self.sb_aux_qnt_hooks.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u0442 \u0446\u0435\u043b\u043e\u0435 \u0447\u0438\u0441\u043b\u043e; \u0434\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u0430\u044f \u0432\u0435\u0440\u0445\u043d\u044f\u044f \u0433\u0440\u0430\u043d\u0438\u0446\u0430 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u0430.", None))
#endif // QT_CONFIG(tooltip)
        self.lb_aux_drum_diam.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0414\u0438\u0430\u043c\u0435\u0442\u0440 \u0431\u0430\u0440\u0430\u0431\u0430\u043d\u0430, \u043c\u043c", None))
        self.cb_aux_drum_diam.setItemText(0, QCoreApplication.translate("AdditionalParametersForm", u"159", None))
        self.cb_aux_drum_diam.setItemText(1, QCoreApplication.translate("AdditionalParametersForm", u"254", None))
        self.cb_aux_drum_diam.setItemText(2, QCoreApplication.translate("AdditionalParametersForm", u"273", None))
        self.cb_aux_drum_diam.setItemText(3, QCoreApplication.translate("AdditionalParametersForm", u"325", None))
        self.cb_aux_drum_diam.setItemText(4, QCoreApplication.translate("AdditionalParametersForm", u"385", None))
        self.cb_aux_drum_diam.setItemText(5, QCoreApplication.translate("AdditionalParametersForm", u"404", None))
        self.cb_aux_drum_diam.setItemText(6, QCoreApplication.translate("AdditionalParametersForm", u"426", None))
        self.cb_aux_drum_diam.setItemText(7, QCoreApplication.translate("AdditionalParametersForm", u"510", None))
        self.cb_aux_drum_diam.setItemText(8, QCoreApplication.translate("AdditionalParametersForm", u"530", None))
        self.cb_aux_drum_diam.setItemText(9, QCoreApplication.translate("AdditionalParametersForm", u"550", None))
        self.cb_aux_drum_diam.setItemText(10, QCoreApplication.translate("AdditionalParametersForm", u"610", None))
        self.cb_aux_drum_diam.setItemText(11, QCoreApplication.translate("AdditionalParametersForm", u"630", None))
        self.cb_aux_drum_diam.setItemText(12, QCoreApplication.translate("AdditionalParametersForm", u"650", None))
        self.cb_aux_drum_diam.setItemText(13, QCoreApplication.translate("AdditionalParametersForm", u"700", None))
        self.cb_aux_drum_diam.setItemText(14, QCoreApplication.translate("AdditionalParametersForm", u"750", None))
        self.cb_aux_drum_diam.setItemText(15, QCoreApplication.translate("AdditionalParametersForm", u"800", None))
        self.cb_aux_drum_diam.setItemText(16, QCoreApplication.translate("AdditionalParametersForm", u"850", None))
        self.cb_aux_drum_diam.setItemText(17, QCoreApplication.translate("AdditionalParametersForm", u"900", None))
        self.cb_aux_drum_diam.setItemText(18, QCoreApplication.translate("AdditionalParametersForm", u"950", None))
        self.cb_aux_drum_diam.setItemText(19, QCoreApplication.translate("AdditionalParametersForm", u"1000", None))
        self.cb_aux_drum_diam.setItemText(20, QCoreApplication.translate("AdditionalParametersForm", u"1065", None))
        self.cb_aux_drum_diam.setItemText(21, QCoreApplication.translate("AdditionalParametersForm", u"1250", None))
        self.cb_aux_drum_diam.setItemText(22, QCoreApplication.translate("AdditionalParametersForm", u"1300", None))
        self.cb_aux_drum_diam.setItemText(23, QCoreApplication.translate("AdditionalParametersForm", u"1400", None))
        self.cb_aux_drum_diam.setItemText(24, QCoreApplication.translate("AdditionalParametersForm", u"1500", None))
        self.cb_aux_drum_diam.setItemText(25, QCoreApplication.translate("AdditionalParametersForm", u"1600", None))

        self.lb_aux_gripperty.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0413\u0440\u0435\u0439\u0444\u0435\u0440\u043d\u044b\u0439 \u043f\u043e\u0434\u044a\u0451\u043c", None))
        self.lb_is_aux_trolley.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0415\u0441\u0442\u044c \u0441\u043e\u0431\u0441\u0442\u0432\u0435\u043d\u043d\u0430\u044f \u0442\u0435\u043b\u0435\u0436\u043a\u0430", None))
        self.lb_aux_trolley_speed.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0421\u043a\u043e\u0440\u043e\u0441\u0442\u044c \u0432\u0441\u043f\u043e\u043c\u043e\u0433\u0430\u0442\u0435\u043b\u044c\u043d\u043e\u0439 \u0442\u0435\u043b\u0435\u0436\u043a\u0438", None))
#if QT_CONFIG(tooltip)
        self.dsb_aux_trolley_speed.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane: 0.01\u2026150; 0 \u043e\u0437\u043d\u0430\u0447\u0430\u0435\u0442 \u00ab\u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u043e\u00bb.", None))
#endif // QT_CONFIG(tooltip)
        self.dsb_aux_trolley_speed.setSpecialValueText(QCoreApplication.translate("AdditionalParametersForm", u"\u2014 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u043e \u2014", None))
        self.lb_aux_qnt_trolley_wheel.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u043a\u043e\u043b\u0451\u0441 \u0432\u0441\u043f\u043e\u043c\u043e\u0433\u0430\u0442\u0435\u043b\u044c\u043d\u043e\u0439 \u0442\u0435\u043b\u0435\u0436\u043a\u0438", None))
        self.cb_aux_qnt_trolley_wheel.setItemText(0, QCoreApplication.translate("AdditionalParametersForm", u"4", None))
        self.cb_aux_qnt_trolley_wheel.setItemText(1, QCoreApplication.translate("AdditionalParametersForm", u"8", None))

        self.lb_aux_qnt_trolley_drive.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u043f\u0440\u0438\u0432\u043e\u0434\u043e\u0432 \u0432\u0441\u043f\u043e\u043c\u043e\u0433\u0430\u0442\u0435\u043b\u044c\u043d\u043e\u0439 \u0442\u0435\u043b\u0435\u0436\u043a\u0438", None))
        self.cb_aux_qnt_trolley_drive.setItemText(0, QCoreApplication.translate("AdditionalParametersForm", u"2", None))
        self.cb_aux_qnt_trolley_drive.setItemText(1, QCoreApplication.translate("AdditionalParametersForm", u"4", None))

        self.lb_aux_trolley_mod.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u0420\u0435\u0436\u0438\u043c \u0440\u0430\u0431\u043e\u0442\u044b \u0432\u0441\u043f\u043e\u043c\u043e\u0433\u0430\u0442\u0435\u043b\u044c\u043d\u043e\u0439 \u0442\u0435\u043b\u0435\u0436\u043a\u0438", None))
#if QT_CONFIG(tooltip)
        self.sb_aux_trolley_mod.setToolTip(QCoreApplication.translate("AdditionalParametersForm", u"Crane: 1\u20268; 0 \u043e\u0437\u043d\u0430\u0447\u0430\u0435\u0442 \u00ab\u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u043e\u00bb.", None))
#endif // QT_CONFIG(tooltip)
        self.sb_aux_trolley_mod.setSpecialValueText(QCoreApplication.translate("AdditionalParametersForm", u"\u2014 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u043e \u2014", None))
        self.gb_trolley_parameters.setTitle(QCoreApplication.translate("AdditionalParametersForm", u"\u041f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b \u0433\u043b\u0430\u0432\u043d\u043e\u0439 \u0442\u0435\u043b\u0435\u0436\u043a\u0438", None))
        self.lb_qnt_trolley_wheel.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u043a\u043e\u043b\u0451\u0441 \u0433\u043b\u0430\u0432\u043d\u043e\u0439 \u0442\u0435\u043b\u0435\u0436\u043a\u0438", None))
        self.cb_qnt_trolley_wheel.setItemText(0, QCoreApplication.translate("AdditionalParametersForm", u"4", None))
        self.cb_qnt_trolley_wheel.setItemText(1, QCoreApplication.translate("AdditionalParametersForm", u"8", None))

        self.lb_qnt_trolley_drive.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u043f\u0440\u0438\u0432\u043e\u0434\u043e\u0432 \u0433\u043b\u0430\u0432\u043d\u043e\u0439 \u0442\u0435\u043b\u0435\u0436\u043a\u0438", None))
        self.cb_qnt_trolley_drive.setItemText(0, QCoreApplication.translate("AdditionalParametersForm", u"2", None))
        self.cb_qnt_trolley_drive.setItemText(1, QCoreApplication.translate("AdditionalParametersForm", u"4", None))

        self.lb_trolley_rail.setText(QCoreApplication.translate("AdditionalParametersForm", u"\u041f\u043e\u0434\u0442\u0435\u043b\u0435\u0436\u0435\u0447\u043d\u044b\u0439 \u0440\u0435\u043b\u044c\u0441", None))
    # retranslateUi

