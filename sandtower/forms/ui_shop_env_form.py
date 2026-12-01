# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'shop_env_form.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDoubleSpinBox, QGridLayout,
    QGroupBox, QHBoxLayout, QLabel, QSizePolicy,
    QSlider, QSpinBox, QTextBrowser, QVBoxLayout,
    QWidget)

class Ui_Shop_env(object):
    def setupUi(self, Shop_env):
        if not Shop_env.objectName():
            Shop_env.setObjectName(u"Shop_env")
        Shop_env.resize(501, 298)
        self.gridLayout_2 = QGridLayout(Shop_env)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gb_feed = QGroupBox(Shop_env)
        self.gb_feed.setObjectName(u"gb_feed")
        self.verticalLayout = QVBoxLayout(self.gb_feed)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.cb_current = QComboBox(self.gb_feed)
        self.cb_current.addItem("")
        self.cb_current.addItem("")
        self.cb_current.setObjectName(u"cb_current")

        self.verticalLayout.addWidget(self.cb_current)

        self.lb_crane_feeding = QLabel(self.gb_feed)
        self.lb_crane_feeding.setObjectName(u"lb_crane_feeding")

        self.verticalLayout.addWidget(self.lb_crane_feeding)

        self.cb_crane_feeding = QComboBox(self.gb_feed)
        self.cb_crane_feeding.addItem("")
        self.cb_crane_feeding.addItem("")
        self.cb_crane_feeding.addItem("")
        self.cb_crane_feeding.addItem("")
        self.cb_crane_feeding.setObjectName(u"cb_crane_feeding")

        self.verticalLayout.addWidget(self.cb_crane_feeding)


        self.gridLayout_2.addWidget(self.gb_feed, 0, 2, 1, 1)

        self.gb_crane_way = QGroupBox(Shop_env)
        self.gb_crane_way.setObjectName(u"gb_crane_way")
        self.gridLayout = QGridLayout(self.gb_crane_way)
        self.gridLayout.setObjectName(u"gridLayout")
        self.lb_rail_way_length = QLabel(self.gb_crane_way)
        self.lb_rail_way_length.setObjectName(u"lb_rail_way_length")

        self.gridLayout.addWidget(self.lb_rail_way_length, 0, 1, 1, 1)

        self.dsb_crane_span = QDoubleSpinBox(self.gb_crane_way)
        self.dsb_crane_span.setObjectName(u"dsb_crane_span")
        self.dsb_crane_span.setDecimals(3)

        self.gridLayout.addWidget(self.dsb_crane_span, 3, 0, 1, 1)

        self.vb_rail_size = QComboBox(self.gb_crane_way)
        self.vb_rail_size.addItem("")
        self.vb_rail_size.setObjectName(u"vb_rail_size")

        self.gridLayout.addWidget(self.vb_rail_size, 1, 1, 1, 1)

        self.sb_rail_way = QSpinBox(self.gb_crane_way)
        self.sb_rail_way.setObjectName(u"sb_rail_way")
        self.sb_rail_way.setMaximum(1000)

        self.gridLayout.addWidget(self.sb_rail_way, 0, 0, 1, 1)

        self.cb_rail_type = QComboBox(self.gb_crane_way)
        self.cb_rail_type.addItem("")
        self.cb_rail_type.addItem("")
        self.cb_rail_type.addItem("")
        self.cb_rail_type.setObjectName(u"cb_rail_type")

        self.gridLayout.addWidget(self.cb_rail_type, 1, 0, 1, 1)

        self.lb_crane_span = QLabel(self.gb_crane_way)
        self.lb_crane_span.setObjectName(u"lb_crane_span")

        self.gridLayout.addWidget(self.lb_crane_span, 2, 0, 1, 1)


        self.gridLayout_2.addWidget(self.gb_crane_way, 0, 1, 1, 1)

        self.gb_clima = QGroupBox(Shop_env)
        self.gb_clima.setObjectName(u"gb_clima")
        self.gridLayout_3 = QGridLayout(self.gb_clima)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.cb_climate = QComboBox(self.gb_clima)
        self.cb_climate.addItem("")
        self.cb_climate.addItem("")
        self.cb_climate.addItem("")
        self.cb_climate.addItem("")
        self.cb_climate.addItem("")
        self.cb_climate.addItem("")
        self.cb_climate.addItem("")
        self.cb_climate.addItem("")
        self.cb_climate.addItem("")
        self.cb_climate.addItem("")
        self.cb_climate.setObjectName(u"cb_climate")
        self.cb_climate.setMinimumSize(QSize(40, 25))
        self.cb_climate.setMaximumSize(QSize(40, 25))

        self.horizontalLayout.addWidget(self.cb_climate)

        self.sb_climate = QSpinBox(self.gb_clima)
        self.sb_climate.setObjectName(u"sb_climate")
        self.sb_climate.setMinimumSize(QSize(40, 25))
        self.sb_climate.setMaximumSize(QSize(40, 25))
        self.sb_climate.setMinimum(1)
        self.sb_climate.setMaximum(5)
        self.sb_climate.setValue(3)

        self.horizontalLayout.addWidget(self.sb_climate)


        self.gridLayout_3.addLayout(self.horizontalLayout, 0, 0, 1, 1)

        self.lb_temp_range = QLabel(self.gb_clima)
        self.lb_temp_range.setObjectName(u"lb_temp_range")

        self.gridLayout_3.addWidget(self.lb_temp_range, 0, 1, 1, 1)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.sl_min_temp = QSlider(self.gb_clima)
        self.sl_min_temp.setObjectName(u"sl_min_temp")
        self.sl_min_temp.setMinimum(-80)
        self.sl_min_temp.setMaximum(5)
        self.sl_min_temp.setValue(-20)
        self.sl_min_temp.setOrientation(Qt.Orientation.Horizontal)
        self.sl_min_temp.setTickPosition(QSlider.TickPosition.TicksAbove)
        self.sl_min_temp.setTickInterval(5)

        self.horizontalLayout_2.addWidget(self.sl_min_temp)

        self.sl_max_temp = QSlider(self.gb_clima)
        self.sl_max_temp.setObjectName(u"sl_max_temp")
        self.sl_max_temp.setMinimum(20)
        self.sl_max_temp.setMaximum(80)
        self.sl_max_temp.setValue(40)
        self.sl_max_temp.setOrientation(Qt.Orientation.Horizontal)
        self.sl_max_temp.setTickPosition(QSlider.TickPosition.TicksAbove)
        self.sl_max_temp.setTickInterval(5)

        self.horizontalLayout_2.addWidget(self.sl_max_temp)


        self.gridLayout_3.addLayout(self.horizontalLayout_2, 1, 0, 1, 2)


        self.gridLayout_2.addWidget(self.gb_clima, 0, 0, 1, 1)

        self.tb_shop_data = QTextBrowser(Shop_env)
        self.tb_shop_data.setObjectName(u"tb_shop_data")

        self.gridLayout_2.addWidget(self.tb_shop_data, 1, 0, 1, 3)


        self.retranslateUi(Shop_env)

        QMetaObject.connectSlotsByName(Shop_env)
    # setupUi

    def retranslateUi(self, Shop_env):
        Shop_env.setWindowTitle(QCoreApplication.translate("Shop_env", u"\u0423\u0441\u043b\u043e\u0432\u0438\u044f \u0440\u0430\u0437\u043c\u0435\u0449\u0435\u043d\u0438\u044f", None))
        self.gb_feed.setTitle(QCoreApplication.translate("Shop_env", u"\u041f\u0438\u0442\u0430\u043d\u0438\u0435 \u043a\u0440\u0430\u043d\u0430:", None))
        self.cb_current.setItemText(0, QCoreApplication.translate("Shop_env", u"400\u0412, 3 \u0444\u0430\u0437\u044b", None))
        self.cb_current.setItemText(1, QCoreApplication.translate("Shop_env", u"220\u0412, \u043f\u043e\u0441\u0442\u043e\u044f\u043d\u043d\u044b\u0439", None))

        self.lb_crane_feeding.setText(QCoreApplication.translate("Shop_env", u"\u0422\u043e\u043a\u043e\u043f\u043e\u0434\u0432\u043e\u0434:", None))
        self.cb_crane_feeding.setItemText(0, QCoreApplication.translate("Shop_env", u"\u041e\u0442\u043a\u0440\u044b\u0442\u044b\u0435 \u0442\u0440\u043e\u043b\u043b\u0435\u0438", None))
        self.cb_crane_feeding.setItemText(1, QCoreApplication.translate("Shop_env", u"\u0417\u0430\u043a\u0440\u044b\u0442\u044b\u0435 \u0442\u0440\u043e\u043b\u043b\u0435\u0438", None))
        self.cb_crane_feeding.setItemText(2, QCoreApplication.translate("Shop_env", u"\u041a\u0430\u0431\u0435\u043b\u044c\u043d\u0430\u044f \u043f\u043e\u0434\u0432\u0435\u0441\u043a\u0430", None))
        self.cb_crane_feeding.setItemText(3, QCoreApplication.translate("Shop_env", u"\u041a\u0430\u0431\u0435\u043b\u044c\u043d\u044b\u0439 \u0431\u0430\u0440\u0430\u0431\u0430\u043d", None))

        self.gb_crane_way.setTitle(QCoreApplication.translate("Shop_env", u"\u041a\u0440\u0430\u043d\u043e\u0432\u044b\u0439 \u043f\u0443\u0442\u044c:", None))
        self.lb_rail_way_length.setText(QCoreApplication.translate("Shop_env", u", \u043c", None))
        self.vb_rail_size.setItemText(0, QCoreApplication.translate("Shop_env", u"70", None))

        self.cb_rail_type.setItemText(0, QCoreApplication.translate("Shop_env", u"\u041a\u0420", None))
        self.cb_rail_type.setItemText(1, QCoreApplication.translate("Shop_env", u"\u0420-", None))
        self.cb_rail_type.setItemText(2, QCoreApplication.translate("Shop_env", u"A", None))

        self.lb_crane_span.setText(QCoreApplication.translate("Shop_env", u"\u041f\u0440\u043e\u043b\u0435\u0442, \u043c:", None))
        self.gb_clima.setTitle(QCoreApplication.translate("Shop_env", u"\u041a\u043b\u0438\u043c\u0430\u0442\u0438\u0447. \u0438\u0441\u043f\u043e\u043b\u043d. \u0413\u041e\u0421\u0422 15150:", None))
        self.cb_climate.setItemText(0, QCoreApplication.translate("Shop_env", u"\u0423", None))
        self.cb_climate.setItemText(1, QCoreApplication.translate("Shop_env", u"\u0423\u0425\u041b", None))
        self.cb_climate.setItemText(2, QCoreApplication.translate("Shop_env", u"\u0422\u0412", None))
        self.cb_climate.setItemText(3, QCoreApplication.translate("Shop_env", u"\u0422\u0421", None))
        self.cb_climate.setItemText(4, QCoreApplication.translate("Shop_env", u"\u0422", None))
        self.cb_climate.setItemText(5, QCoreApplication.translate("Shop_env", u"\u041c", None))
        self.cb_climate.setItemText(6, QCoreApplication.translate("Shop_env", u"\u0422\u041c", None))
        self.cb_climate.setItemText(7, QCoreApplication.translate("Shop_env", u"\u041e\u041c", None))
        self.cb_climate.setItemText(8, QCoreApplication.translate("Shop_env", u"\u0412", None))
        self.cb_climate.setItemText(9, QCoreApplication.translate("Shop_env", u"\u0423\u0422", None))

        self.lb_temp_range.setText(QCoreApplication.translate("Shop_env", u"-20...+40 C", None))
    # retranslateUi

