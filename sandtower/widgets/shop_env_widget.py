"""Ввод условий цеха и связанных параметров кранового пути."""

import json
import os
import sys

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QApplication, QMessageBox, QWidget

from ..forms.ui_shop_env_form import Ui_ShopEnvForm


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
        self.rails_data = self.config.get("rails", {})
        self._init_ui_data()
        self._connect_signals()
        self.update_rail_sizes(self.ui.cb_crane_way_rail.currentText())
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
        if self.rails_data:
            self.ui.cb_crane_way_rail.clear()
            self.ui.cb_crane_way_rail.addItems(self.rails_data)
        self.ui.cb_climate.clear()
        self.ui.cb_climate.addItems(self.config.get("climate_types", []))
        self.ui.cb_current.clear()
        self.ui.cb_current.addItems(self.config.get("currents", []))
        self.ui.cb_crane_feeding.clear()
        self.ui.cb_crane_feeding.addItems(self.config.get("feeding_types", []))
        for slider in (self.ui.sl_temp_min, self.ui.sl_temp_max):
            slider.setSingleStep(5)
            slider.setPageStep(5)

    def _connect_signals(self):
        self.ui.cb_crane_way_rail.currentTextChanged.connect(self.update_rail_sizes)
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
        self.ui.cb_crane_way_rail_size.currentTextChanged.connect(self._on_any_value_changed)

    def update_rail_sizes(self, rail_type: str):
        combo = self.ui.cb_crane_way_rail_size
        combo.blockSignals(True)
        combo.clear()
        combo.addItems(self.rails_data.get(rail_type, []))
        combo.blockSignals(False)
        self._on_any_value_changed()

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
        rail = f"{self.ui.cb_crane_way_rail.currentText()}{self.ui.cb_crane_way_rail_size.currentText()}"
        return {
            "climate": climate,
            "temp_min": self.ui.sl_temp_min.value(),
            "temp_max": self.ui.sl_temp_max.value(),
            "crane_way_length": self.ui.sb_crane_way_length.value(),
            "crane_way_rail": rail,
            "span": self.ui.dsb_span.value(),
            # Сведения для интерфейса, не являющиеся полями Crane.
            "current": self.ui.cb_current.currentText(),
            "feeding": self.ui.cb_crane_feeding.currentText(),
        }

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
