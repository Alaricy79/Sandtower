"""Главное окно с четырьмя страницами исходных данных."""

import ast
import json
from html import escape
from pathlib import Path

from PySide6.QtWidgets import QGroupBox, QMainWindow, QMessageBox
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

        # Задаём стиль непосредственно группам: так заголовки остаются жирными
        # и не меняют начертание названий компонентов внутри групп.
        for page in (
            self.shop_environment,
            self.crane_parameters,
            self.additional_parameters,
            self.crane_standards,
        ):
            for group_box in page.findChildren(QGroupBox):
                group_box.setStyleSheet("QGroupBox::title { font-weight: 700; }")

        self._shared_span_fields = (
            self.shop_environment.ui.dsb_span,
            self.crane_parameters.ui.dsb_span,
        )
        self._syncing_span = False
        first_span, second_span = self._shared_span_fields
        first_span.valueChanged.connect(
            lambda _value: self._sync_span(first_span, second_span)
        )
        second_span.valueChanged.connect(
            lambda _value: self._sync_span(second_span, first_span)
        )
        self._sync_span(first_span, second_span)

        aux_toggle = self.crane_parameters.ui.cb_has_aux_hoist
        aux_toggle.toggled.connect(self.additional_parameters.set_aux_hoist_enabled)
        aux_toggle.toggled.connect(self.crane_standards.set_aux_hoist_enabled)
        self.additional_parameters.set_aux_hoist_enabled(aux_toggle.isChecked())
        self.crane_standards.set_aux_hoist_enabled(aux_toggle.isChecked())

        self.additional_parameters.defaults_requested.connect(self.load_additional_defaults)
        self.crane_standards.defaults_requested.connect(self.load_standard_defaults)
        self.validated_data = None
        for widget in (self.shop_environment, self.crane_parameters, self.additional_parameters, self.crane_standards):
            widget.data_changed.connect(self._inputs_changed)
        self.input_data = {}
        self._inputs_changed()
        self.ui.pb_fill_defaults.clicked.connect(self.fill_all_defaults)
        self.ui.pb_save_inputs.clicked.connect(self.save_and_validate_inputs)

    def _sync_span(self, source, target):
        """Синхронизирует поля пролёта без встречного вызова valueChanged."""
        if self._syncing_span:
            return
        self._syncing_span = True
        try:
            value = source.value()
            if target.value() != value:
                previous_state = target.blockSignals(True)
                target.setValue(value)
                target.blockSignals(previous_state)
        finally:
            self._syncing_span = False

    def collect_input_data(self) -> dict:
        """Объединяет данные всех четырёх страниц по ключам input_description."""
        data = {item.name: None for item in crane.crane_ptah_template_dataset}
        for widget in (self.shop_environment, self.crane_parameters, self.additional_parameters, self.crane_standards):
            data.update({key: value for key, value in widget.get_data().items() if key in data})
        return data

    def _inputs_changed(self, *_):
        self.input_data = self.collect_input_data()
        if self.validated_data is not None:
            self.validated_data = None
            self.ui.tb_input_summary.clear()
            self.ui.statusbar.showMessage("Параметры изменились. Нажмите «Сохранить» для повторной проверки.")

    def _calculate_defaults(self):
        return self.crane_parameters.calculate_defaults()

    def fill_all_defaults(self):
        """Вычисляет один набор Crane-дефолтов и применяет его на всех страницах."""
        input_data = self.crane_parameters._build_base_input_data()
        for key in (
            "bridge_mod", "trolley_mod", "aux_mod", "hoist_speed", "aux_hoist_speed",
            "bridge_speed", "trolley_speed",
        ):
            input_data[key] = None
        if self.crane_parameters.ui.cb_has_aux_hoist.isChecked():
            input_data["aux_height"] = None

        try:
            processor = crane.PP(crane.crane_ptah_template_dataset)
            processor.fit(input_data)
            processor.process()
        except Exception as error:
            QMessageBox.warning(
                self,
                "Не удалось заполнить умолчания",
                f"Crane не смог вычислить значения. Проверьте обязательные параметры крана:\n{error}",
            )
            return

        defaults = processor.result_data
        self.shop_environment.apply_defaults(defaults)
        self.crane_parameters.apply_defaults(defaults)
        for group in self.additional_parameters.GROUPS:
            self.additional_parameters.apply_defaults(defaults, group)
        for group in self.crane_standards.GROUP_FIELDS:
            self.crane_standards.apply_defaults(defaults, group)
        self.ui.statusbar.showMessage("Умолчания Crane применены ко всем формам.")

    def load_additional_defaults(self, group: str):
        result = self._calculate_defaults()
        if result:
            self.additional_parameters.apply_defaults(result, group)

    def load_standard_defaults(self, group: str):
        result = self._calculate_defaults()
        if result:
            self.crane_standards.apply_defaults(result, group)

    def save_and_validate_inputs(self):
        """Валидирует набор Crane и выводит описание плюс JSON при успехе."""
        input_data = self.collect_input_data()
        try:
            processor = crane.PP(crane.crane_ptah_template_dataset)
            processor.fit(input_data)
            processor.process()
        except Exception as error:
            self.validated_data = None
            self.ui.tb_input_summary.clear()
            QMessageBox.warning(
                self,
                "Ошибка проверки исходных данных",
                f"Crane не принял введённые параметры:\n{error}",
            )
            return

        # Сохраняем полный набор полей, включая None, и используем
        # вычисленные Crane значения там, где обработчик подставил умолчания.
        self.validated_data = {
            key: processor.result_data.get(key, value)
            for key, value in input_data.items()
        }
        self.input_data = dict(self.validated_data)
        self.ui.tb_input_summary.setHtml(self._build_summary_html(self.validated_data))
        self.ui.statusbar.showMessage("Проверка Crane пройдена; сводка и JSON обновлены.")

    @staticmethod
    def _load_input_descriptions() -> dict:
        path = Path(__file__).with_name("input_description.txt")
        text = path.read_text(encoding="utf-8")
        marker = "input_data_description ="
        return ast.literal_eval(text.split(marker, 1)[1].strip())

    @staticmethod
    def _json_default(value):
        if hasattr(value, "item"):
            return value.item()
        return str(value)

    def _build_summary_html(self, data: dict) -> str:
        descriptions = self._load_input_descriptions()
        rows = []
        for key, value in data.items():
            description = escape(descriptions.get(key, key))
            if value is None:
                rendered = "<i>не задано</i>"
            elif isinstance(value, dict):
                rendered = escape(str(value.get("name", "")))
            elif key == "mod":
                rendered = escape(f"A{value}")
            elif key.endswith("_mod"):
                rendered = escape(f"M{value}")
            elif key.endswith("speed"):
                rendered = escape(f"{float(value):.2f}")
            else:
                rendered = escape(str(value))
            rows.append(f"<tr><td>{description}</td><td><b>{rendered}</b></td></tr>")

        json_data = {
            key: value.get("name") if isinstance(value, dict) and "name" in value else value
            for key, value in data.items()
        }
        json_text = json.dumps(
            json_data,
            ensure_ascii=False,
            indent=2,
            default=self._json_default,
        )
        return (
            "<style>body{font-family:Segoe UI, sans-serif} table{border-collapse:collapse;width:100%}"
            "td{border-bottom:1px solid #ddd;padding:4px 8px;vertical-align:top}"
            "td:first-child{width:55%} pre{white-space:pre-wrap;background:#f4f6f8;padding:10px}</style>"
            "<h2>Проверенные исходные параметры</h2>"
            "<table>" + "".join(rows) + "</table>"
            "<h2>JSON</h2><pre>" + escape(json_text) + "</pre>"
        )
