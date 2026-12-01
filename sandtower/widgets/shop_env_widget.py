import json
import os
import sys
from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget, QMessageBox, QApplication
from forms.ui_shop_env_form import Ui_Shop_env


def get_config_path(filename: str) -> str:
    """Возвращает полный путь к файлу внутри папки configs/"""
    if getattr(sys, 'frozen', False):
        base_dir = os.path.dirname(sys.executable)
    else:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, "configs", filename)


class ShopEnvWidget(QWidget):
    # Сигнал для передачи словаря с данными в расчет крана
    data_changed = Signal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_Shop_env()
        self.ui.setupUi(self)

        # 1. Загружаем справочники из configs/shop_config.json
        self.config = self.load_config("shop_config.json")
        self.rails_data = self.config.get("rails", {})

        # 2. Заполняем списки и настраиваем шаг слайдеров
        self._init_ui_data()

        # 3. Подключаем все связи между виджетами
        self._connect_signals()

        # 4. Первичное обновление размеров рельса, температуры и отчета
        self.update_rail_sizes(self.ui.cb_rail_type.currentText())
        self.update_temp_label()
        self._on_any_value_changed()

    def load_config(self, filename: str) -> dict:
        config_path = get_config_path(filename)
        if not os.path.exists(config_path):
            return {}
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            QMessageBox.critical(
                self,
                "Ошибка в файле настроек",
                f"Проверьте запятые и кавычки в configs/{filename}:\n{e}"
            )
            return {}

    def _init_ui_data(self):
        """Заполняет списки из конфига (если он есть) и задает шаг слайдеров"""
        if self.rails_data:
            self.ui.cb_rail_type.clear()
            self.ui.cb_rail_type.addItems(list(self.rails_data.keys()))

        if "climate_types" in self.config:
            self.ui.cb_climate.clear()
            self.ui.cb_climate.addItems(self.config["climate_types"])

        if "currents" in self.config:
            self.ui.cb_current.clear()
            self.ui.cb_current.addItems(self.config["currents"])

        if "feeding_types" in self.config:
            self.ui.cb_crane_feeding.clear()
            self.ui.cb_crane_feeding.addItems(self.config["feeding_types"])

        for slider in (self.ui.sl_min_temp, self.ui.sl_max_temp):
            slider.setSingleStep(5)
            slider.setPageStep(5)

    def _connect_signals(self):
        """Все связи между виджетами формы"""
        # Смена типа рельса -> обновление списка размеров
        self.ui.cb_rail_type.currentTextChanged.connect(self.update_rail_sizes)

        # Движение слайдеров температуры -> округление до 5° и обновление метки
        self.ui.sl_min_temp.valueChanged.connect(
            lambda val: self._on_temp_slider_moved(self.ui.sl_min_temp, val)
        )
        self.ui.sl_max_temp.valueChanged.connect(
            lambda val: self._on_temp_slider_moved(self.ui.sl_max_temp, val)
        )

        # Любое изменение на форме -> обновление отчета в tb_shop_data и отправка сигнала
        self.ui.cb_climate.currentTextChanged.connect(self._on_any_value_changed)
        self.ui.sb_climate.valueChanged.connect(self._on_any_value_changed)
        self.ui.sb_rail_way.valueChanged.connect(self._on_any_value_changed)
        self.ui.dsb_crane_span.valueChanged.connect(self._on_any_value_changed)
        self.ui.vb_rail_size.currentTextChanged.connect(self._on_any_value_changed)
        self.ui.cb_current.currentTextChanged.connect(self._on_any_value_changed)
        self.ui.cb_crane_feeding.currentTextChanged.connect(self._on_any_value_changed)

    def update_rail_sizes(self, rail_type: str):
        """Подставляет размеры рельса для выбранного типа"""
        self.ui.vb_rail_size.blockSignals(True)
        self.ui.vb_rail_size.clear()
        sizes = self.rails_data.get(rail_type, [])
        self.ui.vb_rail_size.addItems(sizes)
        self.ui.vb_rail_size.blockSignals(False)

        self._on_any_value_changed()

    def _on_temp_slider_moved(self, slider, value: int, step: int = 5):
        """Примагничивает ползунок к шагу 5 градусов и обновляет метку и отчет"""
        snapped = round(value / step) * step
        if snapped != value:
            slider.blockSignals(True)
            slider.setValue(snapped)
            slider.blockSignals(False)

        self.update_temp_label()
        self._on_any_value_changed()

    def update_temp_label(self):
        """Обновляет метку lb_temp_range"""
        t_min = self.ui.sl_min_temp.value()
        t_max = self.ui.sl_max_temp.value()
        min_str = f"{t_min:+d}" if t_min != 0 else "0"
        max_str = f"{t_max:+d}" if t_max != 0 else "0"
        self.ui.lb_temp_range.setText(f"{min_str}...{max_str} °C")

    def _on_any_value_changed(self):
        """Обновляет текст отчета в QTextBrowser и уведомляет внешние модули"""
        data = self.get_data()
        self.update_report(data)
        self.data_changed.emit(data)

    def update_report(self, data: dict):
            """Формирует HTML-отчет и подсвечивает красным нестандартные условия"""
            def alert(text: str) -> str:
                return f'<span style="color: #d93025; font-weight: bold;">{text}</span>'

            # 1. Проверка длины пути (если 0 -> красным "неизвестно")
            way_len = data['rail_way_length']
            way_str = f"{way_len} м" if way_len > 0 else alert("неизвестно")
            # 1а. Проверка пролета (если 0 -> красным "0")
            crane_span = data['crane_span']
            crane_span_str = f'{crane_span} м' if crane_span > 0 else alert("Обязательно указать!")


            # 2. Проверка температурного диапазона (ниже -40 или выше +40 -> красным)
            temp_str = data['temp_range_str']
            if data['temp_min'] < -40 or data['temp_max'] > 40:
                temp_str = alert(temp_str)

            # 3. Проверка питания (если не "400В, 3 фазы" -> красным)
            current_str = data['current']
            if current_str != "400В, 3 фазы":
                current_str = alert(current_str)

            html_report = f"""
            <b>Сводка условий эксплуатации и размещения крана:</b>
            <ul style="margin-top: 6px; margin-bottom: 0px;">
                <li><b>Климатическое исполнение (ГОСТ 15150):</b> {data['climate']}</li>
                <li><b>Рабочий диапазон температур:</b> {temp_str}</li>
                <li><b>Подкрановый рельс:</b> {data['rail_full']} (тип: {data['rail_type']}, размер: {data['rail_size']})</li>
                <li><b>Длина кранового пути:</b> {way_str}</li>
                <li><b>Пролет крана:</b> {crane_span_str}</li>
                <li><b>Питание крана:</b> {current_str}</li>
                <li><b>Тип токоподвода:</b> {data['feeding']}</li>
            </ul>
            """
            self.ui.tb_shop_data.setHtml(html_report)

    def get_data(self) -> dict:
        """Собирает все данные формы в словарь для передачи в расчет крана или Excel"""
        climate_full = f"{self.ui.cb_climate.currentText()}{self.ui.sb_climate.value()}"
        rail_type = self.ui.cb_rail_type.currentText()
        rail_size = self.ui.vb_rail_size.currentText()        
        # Убираем лишний дефис при склейке для рельсов типа "Р-" -> "Р24" (или оставляем как есть, если нужно)
        rail_full = f"{rail_type}{rail_size}"

        return {
            "climate": climate_full,                          # например, "У3"
            "temp_min": self.ui.sl_min_temp.value(),          # int
            "temp_max": self.ui.sl_max_temp.value(),          # int
            "temp_range_str": self.ui.lb_temp_range.text(),   # например, "-20...+40 °C"
            "rail_way_length": self.ui.sb_rail_way.value(),   # int (м)
            "rail_type": rail_type,                           # "КР", "Р-", "A"
            "rail_size": rail_size,                           # "70", "80"...
            "rail_full": rail_full,                           # "КР70", "Р24", "A45"
            "crane_span": self.ui.dsb_crane_span.value(),     # float
            "current": self.ui.cb_current.currentText(),
            "feeding": self.ui.cb_crane_feeding.currentText(),
        }


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ShopEnvWidget()
    window.show()
    sys.exit(app.exec())
