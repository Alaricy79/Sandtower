"""Главное окно приложения Sandtower."""

from PySide6.QtWidgets import QMainWindow

from .forms.ui_main_window import Ui_MainWindow
from .widgets.additional_parameters_widget import AdditionalParametersWidget
from .widgets.base_crane_parameters_widget import BaseCraneParametersWidget
from .widgets.bridge_parameters_widget import BridgeParametersWidget
from .widgets.shop_env_widget import ShopEnvWidget


class MainWindow(QMainWindow):
    """Объединяет формы характеристик крана и условий эксплуатации."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.crane_parameters = BaseCraneParametersWidget(self.ui.tab_crane_parameters)
        self.shop_environment = ShopEnvWidget(self.ui.tab_shop_environment)
        self.additional_parameters = AdditionalParametersWidget(
            self.ui.tab_additional_parameters
        )
        self.bridge_parameters = BridgeParametersWidget(self.ui.tab_bridge_parameters)

        self.ui.verticalLayout_crane_parameters.addWidget(self.crane_parameters)
        self.ui.verticalLayout_shop_environment.addWidget(self.shop_environment)
        self.ui.verticalLayout_additional_parameters.addWidget(self.additional_parameters)
        self.ui.verticalLayout_bridge_parameters.addWidget(self.bridge_parameters)

        span_fields = (
            self.crane_parameters.ui.dsb_crane_span,
            self.shop_environment.ui.dsb_crane_span,
            self.bridge_parameters.ui.dsb_crane_span,
        )
        for source in span_fields:
            for target in span_fields:
                if target is not source:
                    source.valueChanged.connect(target.setValue)
        for field in span_fields[1:]:
            field.setValue(span_fields[0].value())

        self.additional_parameters.set_aux_hoist_enabled(
            self.crane_parameters.ui.cb_aux_hoist.isChecked()
        )
        self.crane_parameters.ui.cb_aux_hoist.toggled.connect(
            self.additional_parameters.set_aux_hoist_enabled
        )
        self.additional_parameters.defaults_requested.connect(
            self.load_additional_defaults
        )
        self.bridge_parameters.defaults_requested.connect(
            self.load_bridge_defaults
        )

    def load_additional_defaults(self, group: str):
        """Получает стандартные значения из того же CraneProcessor, что и базовая форма."""
        result = self.crane_parameters.calculate_defaults()
        if result:
            self.additional_parameters.apply_defaults(result, group)

    def load_bridge_defaults(self):
        """Запрашивает у crane значения параметров моста по умолчанию."""
        result = self.crane_parameters.calculate_defaults()
        if result:
            self.bridge_parameters.apply_defaults(result)
