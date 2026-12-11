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

class Ui_ShopEnvForm(object):
    def setupUi(self, ShopEnvForm):
        if not ShopEnvForm.objectName():
            ShopEnvForm.setObjectName(u"ShopEnvForm")
        ShopEnvForm.resize(501, 351)
        self.gridLayout_2 = QGridLayout(ShopEnvForm)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gb_feed = QGroupBox(ShopEnvForm)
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

        self.gb_crane_way = QGroupBox(ShopEnvForm)
        self.gb_crane_way.setObjectName(u"gb_crane_way")
        self.gridLayout = QGridLayout(self.gb_crane_way)
        self.gridLayout.setObjectName(u"gridLayout")
        self.lb_crane_way_length = QLabel(self.gb_crane_way)
        self.lb_crane_way_length.setObjectName(u"lb_crane_way_length")

        self.gridLayout.addWidget(self.lb_crane_way_length, 0, 1, 1, 1)

        self.dsb_span = QDoubleSpinBox(self.gb_crane_way)
        self.dsb_span.setObjectName(u"dsb_span")
        self.dsb_span.setDecimals(3)
        self.dsb_span.setMinimum(0.000000000000000)
        self.dsb_span.setMaximum(70.000000000000000)

        self.gridLayout.addWidget(self.dsb_span, 3, 0, 1, 1)

        self.sb_crane_way_length = QSpinBox(self.gb_crane_way)
        self.sb_crane_way_length.setObjectName(u"sb_crane_way_length")
        self.sb_crane_way_length.setMaximum(2147483647)
        self.sb_crane_way_length.setMinimum(0)

        self.gridLayout.addWidget(self.sb_crane_way_length, 0, 0, 1, 1)

        self.cb_crane_way_rail = QComboBox(self.gb_crane_way)
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.addItem("")
        self.cb_crane_way_rail.setObjectName(u"cb_crane_way_rail")

        self.gridLayout.addWidget(self.cb_crane_way_rail, 1, 0, 1, 2)

        self.lb_span = QLabel(self.gb_crane_way)
        self.lb_span.setObjectName(u"lb_span")

        self.gridLayout.addWidget(self.lb_span, 2, 0, 1, 1)


        self.gridLayout_2.addWidget(self.gb_crane_way, 0, 1, 1, 1)

        self.gb_climate = QGroupBox(ShopEnvForm)
        self.gb_climate.setObjectName(u"gb_climate")
        self.gridLayout_3 = QGridLayout(self.gb_climate)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.cb_climate = QComboBox(self.gb_climate)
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

        self.sb_climate = QSpinBox(self.gb_climate)
        self.sb_climate.setObjectName(u"sb_climate")
        self.sb_climate.setMinimumSize(QSize(40, 25))
        self.sb_climate.setMaximumSize(QSize(40, 25))
        self.sb_climate.setMinimum(1)
        self.sb_climate.setMaximum(9)
        self.sb_climate.setValue(3)

        self.horizontalLayout.addWidget(self.sb_climate)


        self.gridLayout_3.addLayout(self.horizontalLayout, 0, 0, 1, 1)

        self.lb_temp_range = QLabel(self.gb_climate)
        self.lb_temp_range.setObjectName(u"lb_temp_range")

        self.gridLayout_3.addWidget(self.lb_temp_range, 0, 1, 1, 1)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.sl_temp_min = QSlider(self.gb_climate)
        self.sl_temp_min.setObjectName(u"sl_temp_min")
        self.sl_temp_min.setMinimum(-60)
        self.sl_temp_min.setMaximum(5)
        self.sl_temp_min.setValue(-20)
        self.sl_temp_min.setOrientation(Qt.Orientation.Horizontal)
        self.sl_temp_min.setTickPosition(QSlider.TickPosition.TicksAbove)
        self.sl_temp_min.setTickInterval(5)

        self.horizontalLayout_2.addWidget(self.sl_temp_min)

        self.sl_temp_max = QSlider(self.gb_climate)
        self.sl_temp_max.setObjectName(u"sl_temp_max")
        self.sl_temp_max.setMinimum(30)
        self.sl_temp_max.setMaximum(80)
        self.sl_temp_max.setValue(40)
        self.sl_temp_max.setOrientation(Qt.Orientation.Horizontal)
        self.sl_temp_max.setTickPosition(QSlider.TickPosition.TicksAbove)
        self.sl_temp_max.setTickInterval(5)

        self.horizontalLayout_2.addWidget(self.sl_temp_max)


        self.gridLayout_3.addLayout(self.horizontalLayout_2, 1, 0, 1, 2)


        self.gridLayout_2.addWidget(self.gb_climate, 0, 0, 1, 1)

        self.tb_shop_data = QTextBrowser(ShopEnvForm)
        self.tb_shop_data.setObjectName(u"tb_shop_data")

        self.gridLayout_2.addWidget(self.tb_shop_data, 1, 0, 1, 3)


        self.retranslateUi(ShopEnvForm)

        QMetaObject.connectSlotsByName(ShopEnvForm)
    # setupUi

    def retranslateUi(self, ShopEnvForm):
        ShopEnvForm.setWindowTitle(QCoreApplication.translate("ShopEnvForm", u"\u0423\u0441\u043b\u043e\u0432\u0438\u044f \u0440\u0430\u0437\u043c\u0435\u0449\u0435\u043d\u0438\u044f", None))
        self.gb_feed.setTitle(QCoreApplication.translate("ShopEnvForm", u"\u041f\u0438\u0442\u0430\u043d\u0438\u0435 \u043a\u0440\u0430\u043d\u0430:", None))
        self.cb_current.setItemText(0, QCoreApplication.translate("ShopEnvForm", u"400\u0412, 3 \u0444\u0430\u0437\u044b", None))
        self.cb_current.setItemText(1, QCoreApplication.translate("ShopEnvForm", u"220\u0412, \u043f\u043e\u0441\u0442\u043e\u044f\u043d\u043d\u044b\u0439", None))

        self.lb_crane_feeding.setText(QCoreApplication.translate("ShopEnvForm", u"\u0422\u043e\u043a\u043e\u043f\u043e\u0434\u0432\u043e\u0434:", None))
        self.cb_crane_feeding.setItemText(0, QCoreApplication.translate("ShopEnvForm", u"\u041e\u0442\u043a\u0440\u044b\u0442\u044b\u0435 \u0442\u0440\u043e\u043b\u043b\u0435\u0438", None))
        self.cb_crane_feeding.setItemText(1, QCoreApplication.translate("ShopEnvForm", u"\u0417\u0430\u043a\u0440\u044b\u0442\u044b\u0435 \u0442\u0440\u043e\u043b\u043b\u0435\u0438", None))
        self.cb_crane_feeding.setItemText(2, QCoreApplication.translate("ShopEnvForm", u"\u041a\u0430\u0431\u0435\u043b\u044c\u043d\u0430\u044f \u043f\u043e\u0434\u0432\u0435\u0441\u043a\u0430", None))
        self.cb_crane_feeding.setItemText(3, QCoreApplication.translate("ShopEnvForm", u"\u041a\u0430\u0431\u0435\u043b\u044c\u043d\u044b\u0439 \u0431\u0430\u0440\u0430\u0431\u0430\u043d", None))

        self.gb_crane_way.setTitle(QCoreApplication.translate("ShopEnvForm", u"\u041a\u0440\u0430\u043d\u043e\u0432\u044b\u0439 \u043f\u0443\u0442\u044c:", None))
        self.lb_crane_way_length.setText(QCoreApplication.translate("ShopEnvForm", u", \u043c", None))
        self.dsb_span.setSpecialValueText(QCoreApplication.translate("ShopEnvForm", u"\u2014 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u043e \u2014", None))
#if QT_CONFIG(tooltip)
        self.dsb_span.setToolTip(QCoreApplication.translate("ShopEnvForm", u"Crane: \u043e\u0442 4.5 \u0434\u043e 70 \u043c; 0 \u043e\u0437\u043d\u0430\u0447\u0430\u0435\u0442 \u00ab\u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u043e\u00bb.", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.sb_crane_way_length.setToolTip(QCoreApplication.translate("ShopEnvForm", u"Crane \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u0442 \u0446\u0435\u043b\u043e\u0447\u0438\u0441\u043b\u0435\u043d\u043d\u043e\u0435 \u0437\u043d\u0430\u0447\u0435\u043d\u0438\u0435 \u0434\u043b\u0438\u043d\u044b \u043a\u0440\u0430\u043d\u043e\u0432\u043e\u0433\u043e \u043f\u0443\u0442\u0438.", None))
#endif // QT_CONFIG(tooltip)
        self.cb_crane_way_rail.setItemText(0, QCoreApplication.translate("ShopEnvForm", u"30x50", None))
        self.cb_crane_way_rail.setItemText(1, QCoreApplication.translate("ShopEnvForm", u"50x50", None))
        self.cb_crane_way_rail.setItemText(2, QCoreApplication.translate("ShopEnvForm", u"\u0410100", None))
        self.cb_crane_way_rail.setItemText(3, QCoreApplication.translate("ShopEnvForm", u"\u0410120", None))
        self.cb_crane_way_rail.setItemText(4, QCoreApplication.translate("ShopEnvForm", u"\u0410150", None))
        self.cb_crane_way_rail.setItemText(5, QCoreApplication.translate("ShopEnvForm", u"\u041045", None))
        self.cb_crane_way_rail.setItemText(6, QCoreApplication.translate("ShopEnvForm", u"\u041055", None))
        self.cb_crane_way_rail.setItemText(7, QCoreApplication.translate("ShopEnvForm", u"\u041065", None))
        self.cb_crane_way_rail.setItemText(8, QCoreApplication.translate("ShopEnvForm", u"\u041075", None))
        self.cb_crane_way_rail.setItemText(9, QCoreApplication.translate("ShopEnvForm", u"\u041a\u0420100", None))
        self.cb_crane_way_rail.setItemText(10, QCoreApplication.translate("ShopEnvForm", u"\u041a\u0420120", None))
        self.cb_crane_way_rail.setItemText(11, QCoreApplication.translate("ShopEnvForm", u"\u041a\u0420140", None))
        self.cb_crane_way_rail.setItemText(12, QCoreApplication.translate("ShopEnvForm", u"\u041a\u042070", None))
        self.cb_crane_way_rail.setItemText(13, QCoreApplication.translate("ShopEnvForm", u"\u041a\u042080", None))
        self.cb_crane_way_rail.setItemText(14, QCoreApplication.translate("ShopEnvForm", u"\u0420-24", None))
        self.cb_crane_way_rail.setItemText(15, QCoreApplication.translate("ShopEnvForm", u"\u0420-38", None))
        self.cb_crane_way_rail.setItemText(16, QCoreApplication.translate("ShopEnvForm", u"\u0420-43", None))
        self.cb_crane_way_rail.setItemText(17, QCoreApplication.translate("ShopEnvForm", u"\u0420-50", None))
        self.cb_crane_way_rail.setItemText(18, QCoreApplication.translate("ShopEnvForm", u"\u0420-65", None))
        self.cb_crane_way_rail.setItemText(19, QCoreApplication.translate("ShopEnvForm", u"\u0420-75", None))

        self.lb_span.setText(QCoreApplication.translate("ShopEnvForm", u"\u041f\u0440\u043e\u043b\u0435\u0442, \u043c:", None))
        self.gb_climate.setTitle(QCoreApplication.translate("ShopEnvForm", u"\u041a\u043b\u0438\u043c\u0430\u0442\u0438\u0447. \u0438\u0441\u043f\u043e\u043b\u043d. \u0413\u041e\u0421\u0422 15150:", None))
        self.cb_climate.setItemText(0, QCoreApplication.translate("ShopEnvForm", u"\u0423", None))
        self.cb_climate.setItemText(1, QCoreApplication.translate("ShopEnvForm", u"\u0423\u0425\u041b", None))
        self.cb_climate.setItemText(2, QCoreApplication.translate("ShopEnvForm", u"\u0422\u0412", None))
        self.cb_climate.setItemText(3, QCoreApplication.translate("ShopEnvForm", u"\u0422\u0421", None))
        self.cb_climate.setItemText(4, QCoreApplication.translate("ShopEnvForm", u"\u0422", None))
        self.cb_climate.setItemText(5, QCoreApplication.translate("ShopEnvForm", u"\u041c", None))
        self.cb_climate.setItemText(6, QCoreApplication.translate("ShopEnvForm", u"\u0422\u041c", None))
        self.cb_climate.setItemText(7, QCoreApplication.translate("ShopEnvForm", u"\u041e\u041c", None))
        self.cb_climate.setItemText(8, QCoreApplication.translate("ShopEnvForm", u"\u0412", None))
        self.cb_climate.setItemText(9, QCoreApplication.translate("ShopEnvForm", u"\u0423\u0422", None))

#if QT_CONFIG(tooltip)
        self.sb_climate.setToolTip(QCoreApplication.translate("ShopEnvForm", u"Crane: \u043f\u043e\u0441\u043b\u0435\u0434\u043d\u044f\u044f \u0446\u0438\u0444\u0440\u0430 \u043a\u043b\u0438\u043c\u0430\u0442\u0438\u0447\u0435\u0441\u043a\u043e\u0433\u043e \u0438\u0441\u043f\u043e\u043b\u043d\u0435\u043d\u0438\u044f \u043f\u0440\u0435\u043e\u0431\u0440\u0430\u0437\u0443\u0435\u0442\u0441\u044f \u0432 \u0446\u0435\u043b\u043e\u0435 \u0447\u0438\u0441\u043b\u043e.", None))
#endif // QT_CONFIG(tooltip)
        self.lb_temp_range.setText(QCoreApplication.translate("ShopEnvForm", u"-20...+40 C", None))
#if QT_CONFIG(tooltip)
        self.sl_temp_min.setToolTip(QCoreApplication.translate("ShopEnvForm", u"Crane: \u043e\u0442 \u221260 \u0434\u043e +5 \u00b0C.", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.sl_temp_max.setToolTip(QCoreApplication.translate("ShopEnvForm", u"Crane: \u043e\u0442 +30 \u0434\u043e +80 \u00b0C.", None))
#endif // QT_CONFIG(tooltip)
    # retranslateUi

