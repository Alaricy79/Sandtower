"""Ввод условий цеха и связанных параметров кранового пути."""

import json
import os
import sys

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QApplication, QMessageBox, QWidget

from ..forms.ui_shop_env_form import Ui_ShopEnvForm
from .crane_catalogs import load_crane_rail_names
from .crane_constraints import CLIMATE_SUFFIX_OPTIONS, FIELD_RANGES, INTEGER_MAX


def get_config_path(filename: str) -> str:
    base_dir = (os.path.dirname(sys.executable) if getattr(sys, "frozen", False)
                else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    return os.path.join(base_dir, "configs", filename)


class ShopEnvWidget(QWidget):
    data_changed = Signal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_ShopEnvForm()
        self.ui.setupUi(self)
        self.config = self.load_config("shop_config.json")
        self._init_ui_data()
        self._connect_signals()
        self.update_temp_label()
        self._on_any_value_changed()

    def load_config(self, filename: str) -> dict:
        try:
            with open(get_config_path(filename), encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            return {}
        except json.JSONDecodeError as err:
            QMessageBox.critical(self, "Ошибка настроек", f"Проверьте configs/{filename}:\n{err}")
            return {}

    def _init_ui_data(self):
        self.ui.cb_crane_way_rail.clear()
        self.ui.cb_crane_way_rail.addItem("— не задано —", None)
        for rail_name in load_crane_rail_names():
            self.ui.cb_crane_way_rail.addItem(rail_name, rail_name)
        self.ui.cb_climate.clear()
        self.ui.cb_climate.addItems(self.config.get("climate_types", []))
        suffix_options = CLIMATE_SUFFIX_OPTIONS or (1, 9)
        self.ui.sb_climate.setRange(min(suffix_options), max(suffix_options))
        self.ui.sb_climate.setToolTip(
            "Допустимые цифровые обозначения по валидаторам Crane: "
            + ", ".join(map(str, suffix_options))
        )
        self.ui.sb_crane_way_length.setRange(0, INTEGER_MAX)
        self.ui.sb_crane_way_length.setSpecialValueText("— не задано —")
        self.ui.sb_crane_way_length.setToolTip("Crane принимает целочисленную длину кранового пути.")
        for key, slider in (("temp_min", self.ui.sl_temp_min), ("temp_max", self.ui.sl_temp_max)):
            minimum, maximum = FIELD_RANGES[key]
            slider.setRange(int(minimum), int(maximum))
            slider.setToolTip(f"Границы Crane: {int(minimum)}…{int(maximum)} °C.")
        minimum, maximum = FIELD_RANGES["span"]
        self.ui.dsb_span.setRange(0, maximum)
        self.ui.dsb_span.setSpecialValueText("— не задано —")
        self.ui.dsb_span.setKeyboardTracking(False)
        self.ui.dsb_span.setToolTip(f"Границы Crane: {minimum:g}…{maximum:g} м; 0 означает «не задано».")
        self.ui.dsb_span.valueChanged.connect(lambda value: self._clamp_optional_span(value, minimum))
        self.ui.cb_current.clear()
        self.ui.cb_current.addItems(self.config.get("currents", []))
        self.ui.cb_crane_feeding.clear()
        self.ui.cb_crane_feeding.addItems(self.config.get("feeding_types", []))
        for slider in (self.ui.sl_temp_min, self.ui.sl_temp_max):
            slider.setSingleStep(5)
            slider.setPageStep(5)

    def _connect_signals(self):
        self.ui.cb_crane_way_rail.currentTextChanged.connect(self._on_any_value_changed)
        self.ui.sl_temp_min.valueChanged.connect(self._on_temp_slider_moved)
        self.ui.sl_temp_max.valueChanged.connect(self._on_temp_slider_moved)
        for widget, signal in (
            (self.ui.cb_climate, self.ui.cb_climate.currentTextChanged),
            (self.ui.sb_climate, self.ui.sb_climate.valueChanged),
            (self.ui.sb_crane_way_length, self.ui.sb_crane_way_length.valueChanged),
            (self.ui.dsb_span, self.ui.dsb_span.valueChanged),
            (self.ui.cb_current, self.ui.cb_current.currentTextChanged),
            (self.ui.cb_crane_feeding, self.ui.cb_crane_feeding.currentTextChanged),
        ):
            signal.connect(self._on_any_value_changed)

    def _clamp_optional_span(self, value: float, minimum: float):
        if 0 < value < minimum:
            self.ui.dsb_span.blockSignals(True)
            self.ui.dsb_span.setValue(minimum)
            self.ui.dsb_span.blockSignals(False)

    def _on_temp_slider_moved(self, *_):
        slider = self.sender()
        value = slider.value()
        snapped = round(value / 5) * 5
        if value != snapped:
            slider.blockSignals(True)
            slider.setValue(snapped)
            slider.blockSignals(False)
        self.update_temp_label()
        self._on_any_value_changed()

    def update_temp_label(self):
        low, high = self.ui.sl_temp_min.value(), self.ui.sl_temp_max.value()
        fmt = lambda value: f"{value:+d}" if value else "0"
        self.ui.lb_temp_range.setText(f"{fmt(low)}...{fmt(high)} °C")

    def get_data(self) -> dict:
        climate = f"{self.ui.cb_climate.currentText()}{self.ui.sb_climate.value()}"
        span = self.ui.dsb_span.value()
        return {
            "climate": climate,
            "temp_min": self.ui.sl_temp_min.value(),
            "temp_max": self.ui.sl_temp_max.value(),
            "crane_way_length": self.ui.sb_crane_way_length.value() or None,
            "crane_way_rail": self.ui.cb_crane_way_rail.currentData(),
            "span": span if span > 0 else None,
            # Сведения для интерфейса, не являющиеся полями Crane.
            "current": self.ui.cb_current.currentText(),
            "feeding": self.ui.cb_crane_feeding.currentText(),
        }

    def apply_defaults(self, result_data: dict):
        """Заполняет поля цеха значениями, вычисленными Crane."""
        climate = result_data.get("climate")
        if climate:
            matches = []
            for index in range(self.ui.cb_climate.count()):
                climate_type = self.ui.cb_climate.itemText(index)
                suffix = str(climate)[len(climate_type):] if str(climate).startswith(climate_type) else ""
                if suffix.isdigit():
                    matches.append((len(climate_type), index, int(suffix)))
            if matches:
                _, index, suffix = max(matches)
                self.ui.cb_climate.setCurrentIndex(index)
                self.ui.sb_climate.setValue(suffix)
        if result_data.get("temp_min") is not None:
            self.ui.sl_temp_min.setValue(int(result_data["temp_min"]))
        if result_data.get("temp_max") is not None:
            self.ui.sl_temp_max.setValue(int(result_data["temp_max"]))
        rail = result_data.get("crane_way_rail")
        if rail:
            index = self.ui.cb_crane_way_rail.findData(rail)
            if index >= 0:
                self.ui.cb_crane_way_rail.setCurrentIndex(index)
        self._on_any_value_changed()

    def apply_data(self, data: dict, form_state: dict | None = None):
        """Восстанавливает данные страницы условий цеха."""
        form_state = form_state or {}
        climate = data.get("climate")
        if climate:
            matches = [
                (len(option), index, int(str(climate)[len(option):]))
                for index, option in enumerate(self.config.get("climate_types", []))
                if str(climate).startswith(option)
                and str(climate)[len(option):].isdigit()
            ]
            if matches:
                _, index, suffix = max(matches)
                self.ui.cb_climate.setCurrentIndex(index)
                self.ui.sb_climate.setValue(suffix)
        for key, slider in (("temp_min", self.ui.sl_temp_min), ("temp_max", self.ui.sl_temp_max)):
            if data.get(key) is not None:
                slider.setValue(int(data[key]))
        if data.get("crane_way_length") is not None:
            self.ui.sb_crane_way_length.setValue(int(data["crane_way_length"]))
        if "span" in data:
            self.ui.dsb_span.setValue(0 if data["span"] is None else float(data["span"]))
        rail_index = self.ui.cb_crane_way_rail.findData(data.get("crane_way_rail"))
        if rail_index >= 0:
            self.ui.cb_crane_way_rail.setCurrentIndex(rail_index)
        for widget, value in (
            (self.ui.cb_current, data.get("current", form_state.get("current"))),
            (self.ui.cb_crane_feeding, data.get("feeding", form_state.get("feeding"))),
        ):
            index = widget.findText(value) if value else -1
            if index >= 0:
                widget.setCurrentIndex(index)
        self._on_any_value_changed()

    def _on_any_value_changed(self, *_):
        data = self.get_data()
        self.update_report(data)
        self.data_changed.emit(data)

    def update_report(self, data: dict):
        way_len = data["crane_way_length"]
        way_text = f"{way_len} м" if way_len else "не указана"
        span = data["span"]
        span_text = f"{span:g} м" if span else "обязательно указать"
        temp = self.ui.lb_temp_range.text()
        if data["temp_min"] < -40 or data["temp_max"] > 40:
            temp = f'<span style="color:#d93025">{temp}</span>'
        self.ui.tb_shop_data.setHtml(
            "<b>Условия эксплуатации и размещения крана</b><ul>"
            f"<li>Климатическое исполнение: {data['climate']}</li>"
            f"<li>Рабочий диапазон температур: {temp}</li>"
            f"<li>Рельс кранового пути: {data['crane_way_rail']}</li>"
            f"<li>Длина кранового пути: {way_text}</li>"
            f"<li>Пролёт крана: {span_text}</li></ul>"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ShopEnvWidget()
    window.show()
    sys.exit(app.exec())
