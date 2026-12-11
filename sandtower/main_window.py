"""Главное окно с четырьмя страницами исходных данных."""

from PySide6.QtWidgets import QMainWindow
from crane import crane

from .forms.ui_main_window import Ui_MainWindow
from .widgets.additional_parameters_widget import AdditionalParametersWidget
from .widgets.base_crane_parameters_widget import BaseCraneParametersWidget
from .widgets.crane_standards_widget import CraneStandardsWidget
from .widgets.shop_env_widget import ShopEnvWidget


class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.shop_environment = ShopEnvWidget(self.ui.tab_shop_environment)
        self.crane_parameters = BaseCraneParametersWidget(self.ui.tab_crane_parameters)
        self.additional_parameters = AdditionalParametersWidget(self.ui.tab_additional_parameters)
        self.crane_standards = CraneStandardsWidget(self.ui.tab_crane_standards)

        self.ui.verticalLayout_shop_environment.addWidget(self.shop_environment)
        self.ui.verticalLayout_crane_parameters.addWidget(self.crane_parameters)
        self.ui.verticalLayout_additional_parameters.addWidget(self.additional_parameters)
        self.ui.verticalLayout_crane_standards.addWidget(self.crane_standards)

        self._shared_span_fields = (
            self.shop_environment.ui.dsb_span,
            self.crane_parameters.ui.dsb_span,
        )
        for source in self._shared_span_fields:
            for target in self._shared_span_fields:
                if source is not target:
                    source.valueChanged.connect(target.setValue)
        self._shared_span_fields[1].setValue(self._shared_span_fields[0].value())

        aux_toggle = self.crane_parameters.ui.cb_has_aux_hoist
        aux_toggle.toggled.connect(self.additional_parameters.set_aux_hoist_enabled)
        aux_toggle.toggled.connect(self.crane_standards.set_aux_hoist_enabled)
        self.additional_parameters.set_aux_hoist_enabled(aux_toggle.isChecked())
        self.crane_standards.set_aux_hoist_enabled(aux_toggle.isChecked())

        self.additional_parameters.defaults_requested.connect(self.load_additional_defaults)
        self.crane_standards.defaults_requested.connect(self.load_standard_defaults)
        for widget in (self.shop_environment, self.crane_parameters, self.additional_parameters, self.crane_standards):
            widget.data_changed.connect(self._inputs_changed)
        self.input_data = {}
        self._inputs_changed()

    def collect_input_data(self) -> dict:
        """Объединяет данные всех четырёх страниц по ключам input_description."""
        data = {item.name: None for item in crane.crane_ptah_template_dataset}
        for widget in (self.shop_environment, self.crane_parameters, self.additional_parameters, self.crane_standards):
            data.update({key: value for key, value in widget.get_data().items() if key in data})
        return data

    def _inputs_changed(self, *_):
        self.input_data = self.collect_input_data()

    def _calculate_defaults(self):
        return self.crane_parameters.calculate_defaults()

    def load_additional_defaults(self, group: str):
        result = self._calculate_defaults()
        if result:
            self.additional_parameters.apply_defaults(result, group)

    def load_standard_defaults(self, group: str):
        result = self._calculate_defaults()
        if result:
            self.crane_standards.apply_defaults(result, group)
