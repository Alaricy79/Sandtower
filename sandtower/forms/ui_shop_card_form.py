# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'shop_card_form.ui'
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
    QGroupBox, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QRadioButton, QSizePolicy,
    QSpacerItem, QTreeView, QVBoxLayout, QWidget)

from my_widgets.files_group_box import FilesGroupBox
from my_widgets.trolley_scheme_group_box import TrolleySchemeGroupBox

class Ui_Shop_or_site_card_form(object):
    def setupUi(self, Shop_or_site_card_form):
        if not Shop_or_site_card_form.objectName():
            Shop_or_site_card_form.setObjectName(u"Shop_or_site_card_form")
        Shop_or_site_card_form.resize(1021, 703)
        self.gridLayout_5 = QGridLayout(Shop_or_site_card_form)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.pb_save_shop = QPushButton(Shop_or_site_card_form)
        self.pb_save_shop.setObjectName(u"pb_save_shop")

        self.horizontalLayout.addWidget(self.pb_save_shop)

        self.pb_delete_shop = QPushButton(Shop_or_site_card_form)
        self.pb_delete_shop.setObjectName(u"pb_delete_shop")

        self.horizontalLayout.addWidget(self.pb_delete_shop)


        self.gridLayout_5.addLayout(self.horizontalLayout, 1, 0, 1, 2)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.gb_description = QGroupBox(Shop_or_site_card_form)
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

        self.lb_shop_id = QLabel(self.gb_description)
        self.lb_shop_id.setObjectName(u"lb_shop_id")
        sizePolicy.setHeightForWidth(self.lb_shop_id.sizePolicy().hasHeightForWidth())
        self.lb_shop_id.setSizePolicy(sizePolicy)

        self.gridLayout.addWidget(self.lb_shop_id, 0, 1, 1, 2)

        self.lb_shop_name_on_form = QLabel(self.gb_description)
        self.lb_shop_name_on_form.setObjectName(u"lb_shop_name_on_form")
        sizePolicy.setHeightForWidth(self.lb_shop_name_on_form.sizePolicy().hasHeightForWidth())
        self.lb_shop_name_on_form.setSizePolicy(sizePolicy)

        self.gridLayout.addWidget(self.lb_shop_name_on_form, 1, 0, 1, 2)

        self.le_shop_name = QLineEdit(self.gb_description)
        self.le_shop_name.setObjectName(u"le_shop_name")

        self.gridLayout.addWidget(self.le_shop_name, 1, 2, 1, 1)

        self.rb_shop = QRadioButton(self.gb_description)
        self.rb_shop.setObjectName(u"rb_shop")
        self.rb_shop.setChecked(True)

        self.gridLayout.addWidget(self.rb_shop, 2, 0, 1, 2)

        self.rb_site = QRadioButton(self.gb_description)
        self.rb_site.setObjectName(u"rb_site")

        self.gridLayout.addWidget(self.rb_site, 2, 2, 1, 1)


        self.verticalLayout.addWidget(self.gb_description)

        self.gb_geometry = QGroupBox(Shop_or_site_card_form)
        self.gb_geometry.setObjectName(u"gb_geometry")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.gb_geometry.sizePolicy().hasHeightForWidth())
        self.gb_geometry.setSizePolicy(sizePolicy1)
        self.gridLayout_2 = QGridLayout(self.gb_geometry)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.dsb_rail_lenght = QDoubleSpinBox(self.gb_geometry)
        self.dsb_rail_lenght.setObjectName(u"dsb_rail_lenght")
        sizePolicy.setHeightForWidth(self.dsb_rail_lenght.sizePolicy().hasHeightForWidth())
        self.dsb_rail_lenght.setSizePolicy(sizePolicy)
        self.dsb_rail_lenght.setDecimals(0)

        self.gridLayout_2.addWidget(self.dsb_rail_lenght, 1, 0, 1, 1)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer, 0, 4, 1, 1)

        self.dsb_rail_level = QDoubleSpinBox(self.gb_geometry)
        self.dsb_rail_level.setObjectName(u"dsb_rail_level")
        sizePolicy.setHeightForWidth(self.dsb_rail_level.sizePolicy().hasHeightForWidth())
        self.dsb_rail_level.setSizePolicy(sizePolicy)
        self.dsb_rail_level.setDecimals(3)

        self.gridLayout_2.addWidget(self.dsb_rail_level, 2, 0, 1, 1)

        self.dsb_span = QDoubleSpinBox(self.gb_geometry)
        self.dsb_span.setObjectName(u"dsb_span")
        sizePolicy.setHeightForWidth(self.dsb_span.sizePolicy().hasHeightForWidth())
        self.dsb_span.setSizePolicy(sizePolicy)
        self.dsb_span.setDecimals(1)

        self.gridLayout_2.addWidget(self.dsb_span, 0, 0, 1, 1)

        self.lb_rail_type_on_form = QLabel(self.gb_geometry)
        self.lb_rail_type_on_form.setObjectName(u"lb_rail_type_on_form")
        sizePolicy.setHeightForWidth(self.lb_rail_type_on_form.sizePolicy().hasHeightForWidth())
        self.lb_rail_type_on_form.setSizePolicy(sizePolicy)

        self.gridLayout_2.addWidget(self.lb_rail_type_on_form, 3, 2, 1, 1)

        self.cb_rail_type = QComboBox(self.gb_geometry)
        self.cb_rail_type.setObjectName(u"cb_rail_type")
        sizePolicy.setHeightForWidth(self.cb_rail_type.sizePolicy().hasHeightForWidth())
        self.cb_rail_type.setSizePolicy(sizePolicy)

        self.gridLayout_2.addWidget(self.cb_rail_type, 3, 0, 1, 1)

        self.lb_rail_lenght_on_form = QLabel(self.gb_geometry)
        self.lb_rail_lenght_on_form.setObjectName(u"lb_rail_lenght_on_form")
        sizePolicy.setHeightForWidth(self.lb_rail_lenght_on_form.sizePolicy().hasHeightForWidth())
        self.lb_rail_lenght_on_form.setSizePolicy(sizePolicy)

        self.gridLayout_2.addWidget(self.lb_rail_lenght_on_form, 1, 2, 1, 1)

        self.lb_rail_level_on_form = QLabel(self.gb_geometry)
        self.lb_rail_level_on_form.setObjectName(u"lb_rail_level_on_form")
        sizePolicy.setHeightForWidth(self.lb_rail_level_on_form.sizePolicy().hasHeightForWidth())
        self.lb_rail_level_on_form.setSizePolicy(sizePolicy)

        self.gridLayout_2.addWidget(self.lb_rail_level_on_form, 2, 2, 1, 1)

        self.lb_span_on_form = QLabel(self.gb_geometry)
        self.lb_span_on_form.setObjectName(u"lb_span_on_form")
        sizePolicy.setHeightForWidth(self.lb_span_on_form.sizePolicy().hasHeightForWidth())
        self.lb_span_on_form.setSizePolicy(sizePolicy)

        self.gridLayout_2.addWidget(self.lb_span_on_form, 0, 2, 1, 1)

        self.lb_span_precision = QLabel(self.gb_geometry)
        self.lb_span_precision.setObjectName(u"lb_span_precision")
        self.lb_span_precision.setStyleSheet(u"background-color: rgb(170, 0, 255);")

        self.gridLayout_2.addWidget(self.lb_span_precision, 0, 1, 1, 1)


        self.verticalLayout.addWidget(self.gb_geometry)

        self.gb_climate = QGroupBox(Shop_or_site_card_form)
        self.gb_climate.setObjectName(u"gb_climate")
        sizePolicy1.setHeightForWidth(self.gb_climate.sizePolicy().hasHeightForWidth())
        self.gb_climate.setSizePolicy(sizePolicy1)
        self.gridLayout_4 = QGridLayout(self.gb_climate)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.cb_clima_zone = QComboBox(self.gb_climate)
        self.cb_clima_zone.setObjectName(u"cb_clima_zone")
        sizePolicy.setHeightForWidth(self.cb_clima_zone.sizePolicy().hasHeightForWidth())
        self.cb_clima_zone.setSizePolicy(sizePolicy)

        self.gridLayout_4.addWidget(self.cb_clima_zone, 1, 0, 1, 1)

        self.lb_clima_zone_on_form = QLabel(self.gb_climate)
        self.lb_clima_zone_on_form.setObjectName(u"lb_clima_zone_on_form")

        self.gridLayout_4.addWidget(self.lb_clima_zone_on_form, 1, 1, 1, 1)

        self.cb_temperature_range = QComboBox(self.gb_climate)
        self.cb_temperature_range.setObjectName(u"cb_temperature_range")
        sizePolicy.setHeightForWidth(self.cb_temperature_range.sizePolicy().hasHeightForWidth())
        self.cb_temperature_range.setSizePolicy(sizePolicy)

        self.gridLayout_4.addWidget(self.cb_temperature_range, 0, 0, 1, 1)

        self.lb_temerature_range_on_form = QLabel(self.gb_climate)
        self.lb_temerature_range_on_form.setObjectName(u"lb_temerature_range_on_form")

        self.gridLayout_4.addWidget(self.lb_temerature_range_on_form, 0, 1, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_4.addItem(self.horizontalSpacer_2, 0, 2, 1, 1)


        self.verticalLayout.addWidget(self.gb_climate)

        self.gb_profile = QGroupBox(Shop_or_site_card_form)
        self.gb_profile.setObjectName(u"gb_profile")
        self.gridLayout_3 = QGridLayout(self.gb_profile)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.tw_shop_profile = QTreeView(self.gb_profile)
        self.tw_shop_profile.setObjectName(u"tw_shop_profile")

        self.gridLayout_3.addWidget(self.tw_shop_profile, 0, 0, 1, 1)


        self.verticalLayout.addWidget(self.gb_profile)


        self.gridLayout_5.addLayout(self.verticalLayout, 0, 0, 1, 1)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.gb_shop_feeding = TrolleySchemeGroupBox(Shop_or_site_card_form)
        self.gb_shop_feeding.setObjectName(u"gb_shop_feeding")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.gb_shop_feeding.sizePolicy().hasHeightForWidth())
        self.gb_shop_feeding.setSizePolicy(sizePolicy2)

        self.verticalLayout_2.addWidget(self.gb_shop_feeding)

        self.cb_current_type = QComboBox(Shop_or_site_card_form)
        self.cb_current_type.setObjectName(u"cb_current_type")

        self.verticalLayout_2.addWidget(self.cb_current_type)

        self.gb_shop_files = FilesGroupBox(Shop_or_site_card_form)
        self.gb_shop_files.setObjectName(u"gb_shop_files")

        self.verticalLayout_2.addWidget(self.gb_shop_files)


        self.gridLayout_5.addLayout(self.verticalLayout_2, 0, 1, 1, 1)

        self.gridLayout_5.setColumnStretch(0, 1)
        self.gridLayout_5.setColumnStretch(1, 1)

        self.retranslateUi(Shop_or_site_card_form)

        QMetaObject.connectSlotsByName(Shop_or_site_card_form)
    # setupUi

    def retranslateUi(self, Shop_or_site_card_form):
        Shop_or_site_card_form.setWindowTitle(QCoreApplication.translate("Shop_or_site_card_form", u"\u041a\u0430\u0440\u0442\u043e\u0447\u043a\u0430 \u0446\u0435\u0445\u0430", None))
        self.pb_save_shop.setText(QCoreApplication.translate("Shop_or_site_card_form", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.pb_delete_shop.setText(QCoreApplication.translate("Shop_or_site_card_form", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c", None))
        self.gb_description.setTitle(QCoreApplication.translate("Shop_or_site_card_form", u"\u041e\u043f\u0438\u0441\u0430\u043d\u0438\u0435", None))
        self.lb_id_on_form.setText(QCoreApplication.translate("Shop_or_site_card_form", u"ID:", None))
        self.lb_shop_id.setText(QCoreApplication.translate("Shop_or_site_card_form", u"000000", None))
        self.lb_shop_name_on_form.setText(QCoreApplication.translate("Shop_or_site_card_form", u"\u041d\u0430\u0438\u043c\u0435\u043d\u043e\u0432\u0430\u043d\u0438\u0435:", None))
        self.rb_shop.setText(QCoreApplication.translate("Shop_or_site_card_form", u"\u0426\u0435\u0445", None))
        self.rb_site.setText(QCoreApplication.translate("Shop_or_site_card_form", u"\u041f\u043b\u043e\u0449\u0430\u0434\u043a\u0430", None))
        self.gb_geometry.setTitle(QCoreApplication.translate("Shop_or_site_card_form", u"\u0413\u0435\u043e\u043c\u0435\u0442\u0440\u0438\u044f", None))
        self.lb_rail_type_on_form.setText(QCoreApplication.translate("Shop_or_site_card_form", u"\u0422\u0438\u043f \u0440\u0435\u043b\u044c\u0441\u0430", None))
        self.lb_rail_lenght_on_form.setText(QCoreApplication.translate("Shop_or_site_card_form", u"\u0414\u043b\u0438\u043d\u0430 \u043f\u0443\u0442\u0438, \u043c", None))
        self.lb_rail_level_on_form.setText(QCoreApplication.translate("Shop_or_site_card_form", u"\u041e\u0442\u043c\u0435\u0442\u0430\u043a\u0430 \u0433\u043e\u043b\u043e\u0432\u043a\u0438 \u0440\u0435\u043b\u044c\u0441\u0430, \u043c", None))
        self.lb_span_on_form.setText(QCoreApplication.translate("Shop_or_site_card_form", u"\u041f\u0440\u043e\u043b\u0435\u0442, \u043c", None))
        self.lb_span_precision.setText(QCoreApplication.translate("Shop_or_site_card_form", u"_", None))
        self.gb_climate.setTitle(QCoreApplication.translate("Shop_or_site_card_form", u"\u041a\u043b\u0438\u043c\u0430\u0442", None))
        self.lb_clima_zone_on_form.setText(QCoreApplication.translate("Shop_or_site_card_form", u"\u041a\u043b\u0438\u043c\u0430\u0442\u0438\u0447\u0435\u0441\u043a\u0430\u044f \u0437\u043e\u043d\u0430", None))
        self.lb_temerature_range_on_form.setText(QCoreApplication.translate("Shop_or_site_card_form", u"\u0422\u0435\u043c\u043f\u0435\u0440\u0430\u0442\u0443\u0440\u043d\u044b\u0439 \u0434\u0438\u043f\u0430\u0437\u043e\u043d", None))
        self.gb_profile.setTitle(QCoreApplication.translate("Shop_or_site_card_form", u"\u041f\u0440\u043e\u0444\u0438\u043b\u044c", None))
        self.gb_shop_feeding.setTitle(QCoreApplication.translate("Shop_or_site_card_form", u"\u041f\u0438\u0442\u0430\u043d\u0438\u0435", None))
        self.gb_shop_files.setTitle(QCoreApplication.translate("Shop_or_site_card_form", u"\u0424\u0430\u0439\u043b\u044b", None))
    # retranslateUi

