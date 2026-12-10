# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'base_crane_parameters_form.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QDoubleSpinBox, QGridLayout,
    QGroupBox, QHBoxLayout, QLabel, QListWidgetItem,
    QPushButton, QSizePolicy, QSpinBox, QTabWidget,
    QTextBrowser, QVBoxLayout, QWidget)

from ..widgets.crane_files_widget import CraneFilesListWidget

class Ui_base_crane_parameters_form(object):
    def setupUi(self, base_crane_parameters_form):
        if not base_crane_parameters_form.objectName():
            base_crane_parameters_form.setObjectName(u"base_crane_parameters_form")
        base_crane_parameters_form.resize(660, 382)
        self.verticalLayout_main = QVBoxLayout(base_crane_parameters_form)
        self.verticalLayout_main.setObjectName(u"verticalLayout_main")
        self.tabWidget = QTabWidget(base_crane_parameters_form)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tab_base_params = QWidget()
        self.tab_base_params.setObjectName(u"tab_base_params")
        self.gridLayout_5 = QGridLayout(self.tab_base_params)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.gb_capacity = QGroupBox(self.tab_base_params)
        self.gb_capacity.setObjectName(u"gb_capacity")
        self.gridLayout = QGridLayout(self.gb_capacity)
        self.gridLayout.setObjectName(u"gridLayout")
        self.dsb_cap = QDoubleSpinBox(self.gb_capacity)
        self.dsb_cap.setObjectName(u"dsb_cap")

        self.gridLayout.addWidget(self.dsb_cap, 0, 0, 1, 1)

        self.lb_cap = QLabel(self.gb_capacity)
        self.lb_cap.setObjectName(u"lb_cap")

        self.gridLayout.addWidget(self.lb_cap, 0, 1, 1, 1)

        self.cb_aux_hoist = QCheckBox(self.gb_capacity)
        self.cb_aux_hoist.setObjectName(u"cb_aux_hoist")

        self.gridLayout.addWidget(self.cb_aux_hoist, 1, 0, 1, 2)

        self.dsb_aux_cap = QDoubleSpinBox(self.gb_capacity)
        self.dsb_aux_cap.setObjectName(u"dsb_aux_cap")

        self.gridLayout.addWidget(self.dsb_aux_cap, 2, 0, 1, 1)

        self.gridLayout.setColumnStretch(0, 1)
        self.gridLayout.setColumnStretch(1, 4)

        self.gridLayout_5.addWidget(self.gb_capacity, 0, 0, 1, 1)

        self.gb_modes = QGroupBox(self.tab_base_params)
        self.gb_modes.setObjectName(u"gb_modes")
        self.gridLayout_4 = QGridLayout(self.gb_modes)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.sb_crane_mode = QSpinBox(self.gb_modes)
        self.sb_crane_mode.setObjectName(u"sb_crane_mode")
        self.sb_crane_mode.setWrapping(False)
        self.sb_crane_mode.setMinimum(1)
        self.sb_crane_mode.setMaximum(8)

        self.gridLayout_4.addWidget(self.sb_crane_mode, 0, 0, 1, 1)

        self.lb_crane_mode = QLabel(self.gb_modes)
        self.lb_crane_mode.setObjectName(u"lb_crane_mode")

        self.gridLayout_4.addWidget(self.lb_crane_mode, 0, 1, 1, 1)

        self.lb_machinery_modes = QLabel(self.gb_modes)
        self.lb_machinery_modes.setObjectName(u"lb_machinery_modes")

        self.gridLayout_4.addWidget(self.lb_machinery_modes, 1, 0, 1, 2)

        self.sb_cap_mode = QSpinBox(self.gb_modes)
        self.sb_cap_mode.setObjectName(u"sb_cap_mode")
        self.sb_cap_mode.setMinimum(1)
        self.sb_cap_mode.setMaximum(8)

        self.gridLayout_4.addWidget(self.sb_cap_mode, 2, 0, 1, 1)

        self.lb_cap_mode = QLabel(self.gb_modes)
        self.lb_cap_mode.setObjectName(u"lb_cap_mode")

        self.gridLayout_4.addWidget(self.lb_cap_mode, 2, 1, 1, 1)

        self.sb_aux_mode = QSpinBox(self.gb_modes)
        self.sb_aux_mode.setObjectName(u"sb_aux_mode")
        self.sb_aux_mode.setMinimum(1)
        self.sb_aux_mode.setMaximum(8)

        self.gridLayout_4.addWidget(self.sb_aux_mode, 3, 0, 1, 1)

        self.lb_aux_mode = QLabel(self.gb_modes)
        self.lb_aux_mode.setObjectName(u"lb_aux_mode")

        self.gridLayout_4.addWidget(self.lb_aux_mode, 3, 1, 1, 1)

        self.sb_bridge_mode = QSpinBox(self.gb_modes)
        self.sb_bridge_mode.setObjectName(u"sb_bridge_mode")
        self.sb_bridge_mode.setMinimum(1)
        self.sb_bridge_mode.setMaximum(8)

        self.gridLayout_4.addWidget(self.sb_bridge_mode, 4, 0, 1, 1)

        self.lb_bridge_mode = QLabel(self.gb_modes)
        self.lb_bridge_mode.setObjectName(u"lb_bridge_mode")

        self.gridLayout_4.addWidget(self.lb_bridge_mode, 4, 1, 1, 1)

        self.sb_troley_mode = QSpinBox(self.gb_modes)
        self.sb_troley_mode.setObjectName(u"sb_troley_mode")
        self.sb_troley_mode.setMinimum(1)
        self.sb_troley_mode.setMaximum(8)

        self.gridLayout_4.addWidget(self.sb_troley_mode, 5, 0, 1, 1)

        self.lb_trolley_mode = QLabel(self.gb_modes)
        self.lb_trolley_mode.setObjectName(u"lb_trolley_mode")

        self.gridLayout_4.addWidget(self.lb_trolley_mode, 5, 1, 1, 1)

        self.gridLayout_4.setColumnStretch(0, 1)

        self.gridLayout_5.addWidget(self.gb_modes, 0, 1, 2, 1)

        self.gb_speeds = QGroupBox(self.tab_base_params)
        self.gb_speeds.setObjectName(u"gb_speeds")
        self.gridLayout_3 = QGridLayout(self.gb_speeds)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.dsb_cap_speed = QDoubleSpinBox(self.gb_speeds)
        self.dsb_cap_speed.setObjectName(u"dsb_cap_speed")

        self.gridLayout_3.addWidget(self.dsb_cap_speed, 0, 0, 1, 1)

        self.lb_cap_speed = QLabel(self.gb_speeds)
        self.lb_cap_speed.setObjectName(u"lb_cap_speed")

        self.gridLayout_3.addWidget(self.lb_cap_speed, 0, 1, 1, 1)

        self.dsb_aux_speed = QDoubleSpinBox(self.gb_speeds)
        self.dsb_aux_speed.setObjectName(u"dsb_aux_speed")

        self.gridLayout_3.addWidget(self.dsb_aux_speed, 1, 0, 1, 1)

        self.lb_aux_speed = QLabel(self.gb_speeds)
        self.lb_aux_speed.setObjectName(u"lb_aux_speed")

        self.gridLayout_3.addWidget(self.lb_aux_speed, 1, 1, 1, 1)

        self.dsb_bridge_speed = QDoubleSpinBox(self.gb_speeds)
        self.dsb_bridge_speed.setObjectName(u"dsb_bridge_speed")

        self.gridLayout_3.addWidget(self.dsb_bridge_speed, 2, 0, 1, 1)

        self.lb_bridge_speed = QLabel(self.gb_speeds)
        self.lb_bridge_speed.setObjectName(u"lb_bridge_speed")

        self.gridLayout_3.addWidget(self.lb_bridge_speed, 2, 1, 1, 1)

        self.dsb_trolley_speed = QDoubleSpinBox(self.gb_speeds)
        self.dsb_trolley_speed.setObjectName(u"dsb_trolley_speed")

        self.gridLayout_3.addWidget(self.dsb_trolley_speed, 4, 0, 1, 1)

        self.lb_trolley_speed = QLabel(self.gb_speeds)
        self.lb_trolley_speed.setObjectName(u"lb_trolley_speed")

        self.gridLayout_3.addWidget(self.lb_trolley_speed, 4, 1, 1, 1)

        self.pb_x60 = QPushButton(self.gb_speeds)
        self.pb_x60.setObjectName(u"pb_x60")

        self.gridLayout_3.addWidget(self.pb_x60, 5, 0, 1, 2)

        self.gridLayout_3.setColumnStretch(0, 1)
        self.gridLayout_3.setColumnStretch(1, 4)

        self.gridLayout_5.addWidget(self.gb_speeds, 0, 2, 2, 1)

        self.gb_span = QGroupBox(self.tab_base_params)
        self.gb_span.setObjectName(u"gb_span")
        self.dsb_crane_span = QDoubleSpinBox(self.gb_span)
        self.dsb_crane_span.setObjectName(u"dsb_crane_span")
        self.dsb_crane_span.setGeometry(QRect(10, 30, 91, 22))
        self.dsb_crane_span.setDecimals(3)

        self.gridLayout_5.addWidget(self.gb_span, 1, 0, 1, 1)

        self.gb_heights = QGroupBox(self.tab_base_params)
        self.gb_heights.setObjectName(u"gb_heights")
        self.gridLayout_2 = QGridLayout(self.gb_heights)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.dsb_main_height = QDoubleSpinBox(self.gb_heights)
        self.dsb_main_height.setObjectName(u"dsb_main_height")

        self.gridLayout_2.addWidget(self.dsb_main_height, 0, 0, 1, 1)

        self.lb_main_height = QLabel(self.gb_heights)
        self.lb_main_height.setObjectName(u"lb_main_height")

        self.gridLayout_2.addWidget(self.lb_main_height, 0, 1, 1, 1)

        self.dsb_aux_height = QDoubleSpinBox(self.gb_heights)
        self.dsb_aux_height.setObjectName(u"dsb_aux_height")

        self.gridLayout_2.addWidget(self.dsb_aux_height, 1, 0, 1, 1)

        self.lb_aux_height = QLabel(self.gb_heights)
        self.lb_aux_height.setObjectName(u"lb_aux_height")

        self.gridLayout_2.addWidget(self.lb_aux_height, 1, 1, 1, 1)

        self.gridLayout_2.setColumnStretch(0, 1)
        self.gridLayout_2.setColumnStretch(1, 4)

        self.gridLayout_5.addWidget(self.gb_heights, 2, 0, 1, 1)

        self.gb_files = QGroupBox(self.tab_base_params)
        self.gb_files.setObjectName(u"gb_files")
        self.verticalLayout_files = QVBoxLayout(self.gb_files)
        self.verticalLayout_files.setObjectName(u"verticalLayout_files")
        self.lw_crane_files = CraneFilesListWidget(self.gb_files)
        self.lw_crane_files.setObjectName(u"lw_crane_files")

        self.verticalLayout_files.addWidget(self.lw_crane_files)

        self.horizontalLayout_files = QHBoxLayout()
        self.horizontalLayout_files.setObjectName(u"horizontalLayout_files")
        self.pb_add_files = QPushButton(self.gb_files)
        self.pb_add_files.setObjectName(u"pb_add_files")

        self.horizontalLayout_files.addWidget(self.pb_add_files)

        self.pb_remove_file = QPushButton(self.gb_files)
        self.pb_remove_file.setObjectName(u"pb_remove_file")

        self.horizontalLayout_files.addWidget(self.pb_remove_file)


        self.verticalLayout_files.addLayout(self.horizontalLayout_files)


        self.gridLayout_5.addWidget(self.gb_files, 2, 1, 1, 2)

        self.tabWidget.addTab(self.tab_base_params, "")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.gridLayout_6 = QGridLayout(self.tab_2)
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.tb_base_parameters = QTextBrowser(self.tab_2)
        self.tb_base_parameters.setObjectName(u"tb_base_parameters")

        self.gridLayout_6.addWidget(self.tb_base_parameters, 0, 0, 1, 1)

        self.tabWidget.addTab(self.tab_2, "")

        self.verticalLayout_main.addWidget(self.tabWidget)


        self.retranslateUi(base_crane_parameters_form)

        self.tabWidget.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(base_crane_parameters_form)
    # setupUi

    def retranslateUi(self, base_crane_parameters_form):
        base_crane_parameters_form.setWindowTitle(QCoreApplication.translate("base_crane_parameters_form", u"\u0411\u0430\u0437\u043e\u0432\u044b\u0435 \u0445\u0430\u0440\u0430\u043a\u0442\u0435\u0440\u0438\u0441\u0442\u0438\u043a\u0438 \u043a\u0440\u0430\u043d\u0430", None))
        self.gb_capacity.setTitle(QCoreApplication.translate("base_crane_parameters_form", u"\u0413\u0440\u0443\u0437\u043e\u043f\u043e\u0434\u044a\u0435\u043c\u043d\u043e\u0441\u0442\u0438, \u0442:", None))
        self.lb_cap.setText(QCoreApplication.translate("base_crane_parameters_form", u"\u0433\u043b\u0430\u0432\u043d\u044b\u0439 \u043f\u043e\u0434\u044a\u0435\u043c", None))
        self.cb_aux_hoist.setText(QCoreApplication.translate("base_crane_parameters_form", u"\u0412\u0441\u043f\u043e\u043c \u043f\u043e\u0434\u044a\u0435\u043c", None))
        self.gb_modes.setTitle(QCoreApplication.translate("base_crane_parameters_form", u"\u0420\u0435\u0436\u0438\u043c\u044b:", None))
        self.sb_crane_mode.setPrefix(QCoreApplication.translate("base_crane_parameters_form", u"A", None))
        self.lb_crane_mode.setText(QCoreApplication.translate("base_crane_parameters_form", u"\u043a\u0440\u0430\u043d\u0430", None))
        self.lb_machinery_modes.setText(QCoreApplication.translate("base_crane_parameters_form", u"\u041c\u0435\u0445\u0430\u043d\u0438\u0437\u043c\u043e\u0432:", None))
        self.sb_cap_mode.setPrefix(QCoreApplication.translate("base_crane_parameters_form", u"M", None))
        self.lb_cap_mode.setText(QCoreApplication.translate("base_crane_parameters_form", u"\u0433\u043b\u0430\u0432\u043d\u043e\u0433\u043e \u043f\u043e\u0434\u044a\u0435\u043c\u0430", None))
        self.sb_aux_mode.setPrefix(QCoreApplication.translate("base_crane_parameters_form", u"M", None))
        self.lb_aux_mode.setText(QCoreApplication.translate("base_crane_parameters_form", u"\u0432\u0441\u043f\u043e\u043c \u043f\u043e\u0434\u044a\u0435\u043c\u0430", None))
        self.sb_bridge_mode.setPrefix(QCoreApplication.translate("base_crane_parameters_form", u"M", None))
        self.lb_bridge_mode.setText(QCoreApplication.translate("base_crane_parameters_form", u"\u043c\u043e\u0441\u0442\u0430", None))
        self.sb_troley_mode.setPrefix(QCoreApplication.translate("base_crane_parameters_form", u"M", None))
        self.lb_trolley_mode.setText(QCoreApplication.translate("base_crane_parameters_form", u"\u0442\u0435\u043b\u0435\u0436\u043a\u0438", None))
        self.gb_speeds.setTitle(QCoreApplication.translate("base_crane_parameters_form", u"\u0421\u043a\u043e\u0440\u043e\u0441\u0442\u0438, \u043c/\u043c\u0438\u043d :", None))
        self.lb_cap_speed.setText(QCoreApplication.translate("base_crane_parameters_form", u"\u0433\u043b\u0430\u0432\u043d\u044b\u0439 \u043f\u043e\u0434\u044a\u0435\u043c", None))
        self.lb_aux_speed.setText(QCoreApplication.translate("base_crane_parameters_form", u"\u0432\u0441\u043f\u043e\u043c \u043f\u043e\u0434\u044a\u0435\u043c", None))
        self.lb_bridge_speed.setText(QCoreApplication.translate("base_crane_parameters_form", u"\u043c\u043e\u0441\u0442", None))
        self.lb_trolley_speed.setText(QCoreApplication.translate("base_crane_parameters_form", u"\u0442\u0435\u043b\u0435\u0436\u043a\u0430", None))
        self.pb_x60.setText(QCoreApplication.translate("base_crane_parameters_form", u"all x 60", None))
        self.gb_span.setTitle(QCoreApplication.translate("base_crane_parameters_form", u"\u041f\u0440\u043e\u043b\u0435\u0442 \u043a\u0440\u0430\u043d\u0430, \u043c", None))
        self.gb_heights.setTitle(QCoreApplication.translate("base_crane_parameters_form", u"\u0414\u0438\u0430\u043f\u0430\u0437\u043e\u043d\u044b \u043f\u043e\u0434\u044a\u0435\u043c\u0430, \u043c:", None))
        self.lb_main_height.setText(QCoreApplication.translate("base_crane_parameters_form", u"\u0433\u043b\u0430\u0432\u043d\u044b\u0439 \u043f\u043e\u0434\u044a\u0435\u043c", None))
        self.lb_aux_height.setText(QCoreApplication.translate("base_crane_parameters_form", u"\u0432\u0441\u043f\u043e\u043c \u043f\u043e\u0434\u044a\u0435\u043c", None))
        self.gb_files.setTitle(QCoreApplication.translate("base_crane_parameters_form", u"\u0414\u043e\u043a\u0443\u043c\u0435\u043d\u0442\u044b \u0438 \u043f\u0438\u0441\u044c\u043c\u0430 \u0437\u0430\u043a\u0430\u0437\u0447\u0438\u043a\u0430 (\u043f\u0435\u0440\u0435\u0442\u0430\u0449\u0438\u0442\u0435 \u0444\u0430\u0439\u043b\u044b):", None))
        self.pb_add_files.setText(QCoreApplication.translate("base_crane_parameters_form", u"+ \u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c...", None))
        self.pb_remove_file.setText(QCoreApplication.translate("base_crane_parameters_form", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_base_params), QCoreApplication.translate("base_crane_parameters_form", u"\u0411\u0430\u0437\u043e\u0432\u044b\u0435 \u043f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), QCoreApplication.translate("base_crane_parameters_form", u"\u0421\u0432\u043e\u0434\u043a\u0430", None))
    # retranslateUi

