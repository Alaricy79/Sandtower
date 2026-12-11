import sys
from pathlib import Path
from PySide6.QtCore import Signal, QEvent, Qt
from PySide6.QtWidgets import (
    QWidget,
    QMessageBox,
    QApplication,
    QGroupBox,
    QStyle,
    QStyleOptionGroupBox,
)
from crane import crane
from ..forms.ui_base_crane_parameters_form import Ui_base_crane_parameters_form
from .crane_constraints import FIELD_MAX_REFERENCES, FIELD_RANGES, SPEED_FIELDS


class BaseCraneParametersWidget(QWidget):
    data_changed = Signal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_base_crane_parameters_form()
        self.ui.setupUi(self)

        # Возвращаем фокус на первую вкладку при запуске (в .ui сохранилась 1-я)
        self.ui.tabWidget.setCurrentIndex(0)

        self.speed_boxes = [
            self.ui.dsb_hoist_speed,
            self.ui.dsb_aux_hoist_speed,
            self.ui.dsb_bridge_speed,
            self.ui.dsb_trolley_speed,
        ]
        self._configure_crane_limits()

        # Режимы механизмов
        self.machinery_mode_boxes = [
            self.ui.sb_cap_mode,
            self.ui.sb_aux_mod,
            self.ui.sb_bridge_mod,
            self.ui.sb_trolley_mod,
        ]
        self.ui.sb_mod.valueChanged.connect(self.on_crane_mode_changed)

        # Виджеты и подписи вспомогательного подъёма
        self.aux_widgets = [
            self.ui.dsb_aux_cap,
            self.ui.sb_aux_mod,
            self.ui.lb_aux_mod,
            self.ui.dsb_aux_hoist_speed,
            self.ui.lb_aux_hoist_speed,
            self.ui.dsb_aux_height,
            self.ui.lb_aux_height,
        ]

        # Блокировка/разблокировка полей вспомогательного подъёма по чекбоксу
        self.ui.cb_has_aux_hoist.toggled.connect(self.on_aux_hoist_toggled)
        self.on_aux_hoist_toggled(self.ui.cb_has_aux_hoist.isChecked())

        # Делаем кнопку pb_x60 кнопкой-переключателем (залипающей)
        self.ui.pb_x60.setCheckable(True)
        self.ui.pb_x60.toggled.connect(self.on_x60_toggled)

        # Подключаем кнопки и загрузку сохранённых файлов
        self.ui.pb_add_files.clicked.connect(self.ui.lw_crane_files.add_files_via_dialog)
        self.ui.pb_remove_file.clicked.connect(self.ui.lw_crane_files.remove_selected_file)
        data_dir = Path(__file__).resolve().parents[1] / "data" / "crane_files"
        self.ui.lw_crane_files.set_storage_folder(data_dir)

        # Привязываем двойной клик по заголовкам QGroupBox к обработчикам
        self.groupbox_dblclick_handlers = {
            self.ui.gb_capacity: self.on_capacity_title_dblclicked,
            self.ui.gb_modes: self.on_modes_title_dblclicked,
            self.ui.gb_speeds: self.on_speeds_title_dblclicked,
            self.ui.gb_span: self.on_span_title_dblclicked,
            self.ui.gb_heights: self.on_heights_title_dblclicked,
        }
        for group_box in self.groupbox_dblclick_handlers:
            group_box.installEventFilter(self)
            group_box.setMouseTracking(True)

        # Подключаем обновление текстовой сводки tb_base_parameters
        self._connect_summary_signals()
        self.update_summary()

    # --- Обновление сводки (tb_base_parameters) ---

    def _connect_summary_signals(self):
        """Подписывается на изменение всех полей формы для автообновления сводки."""
        all_value_boxes = [
            self.ui.dsb_cap,
            self.ui.dsb_aux_cap,
            self.ui.sb_mod,
            *self.machinery_mode_boxes,
            *self.speed_boxes,
            self.ui.dsb_span,
            self.ui.dsb_height,
            self.ui.dsb_aux_height,
        ]
        for box in all_value_boxes:
            box.valueChanged.connect(self.update_summary)
            box.valueChanged.connect(self._emit_data_changed)
        self.ui.cb_has_aux_hoist.toggled.connect(self._emit_data_changed)
        self.ui.pb_x60.toggled.connect(self._emit_data_changed)

        # Обновляем сводку при добавлении/удалении файлов в списке (в т.ч. через Drag & Drop)
        files_model = self.ui.lw_crane_files.model()
        files_model.rowsInserted.connect(self.update_summary)
        files_model.rowsRemoved.connect(self.update_summary)
        files_model.modelReset.connect(self.update_summary)

        # На всякий случай обновляем при переключении на вкладку "Сводка"
        self.ui.tabWidget.currentChanged.connect(self.update_summary)

    def update_summary(self, *args):
        """Формирует HTML-сводку параметров крана и выводит в tb_base_parameters."""
        has_aux = self.ui.cb_has_aux_hoist.isChecked()
        speed_unit = "м/с" if self.ui.pb_x60.isChecked() else "м/мин"

        # Грузоподъёмность
        cap_str = f"{self.ui.dsb_cap.value():g} т"
        if has_aux:
            cap_str += f" / {self.ui.dsb_aux_cap.value():g} т (вспом.)"

        # Режимы работы
        modes_rows = [
            f"<li>Кран в целом: <b>A{self.ui.sb_mod.value()}</b></li>",
            f"<li>Главный подъём: <b>M{self.ui.sb_cap_mode.value()}</b></li>",
        ]
        if has_aux:
            modes_rows.append(f"<li>Вспомогательный подъём: <b>M{self.ui.sb_aux_mod.value()}</b></li>")
        modes_rows.extend([
            f"<li>Передвижение моста: <b>M{self.ui.sb_bridge_mod.value()}</b></li>",
            f"<li>Передвижение тележки: <b>M{self.ui.sb_trolley_mod.value()}</b></li>",
        ])

        # Скорости
        speeds_rows = [
            f"<li>Главный подъём: <b>{self.ui.dsb_hoist_speed.value():.2f} {speed_unit}</b></li>",
        ]
        if has_aux:
            speeds_rows.append(
                f"<li>Вспомогательный подъём: <b>{self.ui.dsb_aux_hoist_speed.value():.2f} {speed_unit}</b></li>"
            )
        speeds_rows.extend([
            f"<li>Передвижение моста: <b>{self.ui.dsb_bridge_speed.value():.2f} {speed_unit}</b></li>",
            f"<li>Передвижение тележки: <b>{self.ui.dsb_trolley_speed.value():.2f} {speed_unit}</b></li>",
        ])

        # Высоты (диапазоны) подъёма
        heights_rows = [
            f"<li>Главный подъём: <b>{self.ui.dsb_height.value():g} м</b></li>",
        ]
        if has_aux:
            heights_rows.append(
                f"<li>Вспомогательный подъём: <b>{self.ui.dsb_aux_height.value():g} м</b></li>"
            )

        # Документы заказчика
        files_count = self.ui.lw_crane_files.count()
        if files_count > 0:
            file_names = [self.ui.lw_crane_files.item(i).text() for i in range(files_count)]
            files_html = "<br>".join(f"&bull; {name}" for name in file_names)
        else:
            files_html = "<i>Файлы не прикреплены</i>"

        html = f"""
        <style>
            h3 {{ margin-bottom: 6px; color: #1f3a52; }}
            h4 {{ margin-top: 10px; margin-bottom: 4px; color: #2c4d6b; }}
            ul {{ margin-top: 0; margin-bottom: 6px; padding-left: 20px; }}
            p {{ margin-top: 4px; margin-bottom: 6px; }}
        </style>
        <h3>Базовые характеристики крана</h3>
        <p>
            <b>Грузоподъёмность:</b> {cap_str}<br>
            <b>Пролёт крана:</b> {self.ui.dsb_span.value():.3f} м
        </p>

        <h4>Режимы работы (ИСО 4301):</h4>
        <ul>{"".join(modes_rows)}</ul>

        <h4>Скорости механизмов:</h4>
        <ul>{"".join(speeds_rows)}</ul>

        <h4>Диапазоны подъёма:</h4>
        <ul>{"".join(heights_rows)}</ul>

        <h4>Документы и письма заказчика ({files_count}):</h4>
        <p>{files_html}</p>
        """
        self.ui.tb_base_parameters.setHtml(html)
        self._emit_data_changed()

    def get_data(self) -> dict:
        """Возвращает только заполненные базовые поля Crane."""
        values = {
            "cap": self.ui.dsb_cap.value(),
            "mod": self.ui.sb_mod.value(),
            "cap_mode": self.ui.sb_cap_mode.value(),
            "span": self.ui.dsb_span.value(),
            "height": self.ui.dsb_height.value(),
            "hoist_speed": self._speed_for_crane(self.ui.dsb_hoist_speed),
            "bridge_speed": self._speed_for_crane(self.ui.dsb_bridge_speed),
            "trolley_speed": self._speed_for_crane(self.ui.dsb_trolley_speed),
            "bridge_mod": self.ui.sb_bridge_mod.value(),
            "trolley_mod": self.ui.sb_trolley_mod.value(),
        }
        if self.ui.cb_has_aux_hoist.isChecked():
            values.update({
                "aux_cap": self.ui.dsb_aux_cap.value(),
                "aux_height": self.ui.dsb_aux_height.value(),
                "aux_hoist_speed": self._speed_for_crane(self.ui.dsb_aux_hoist_speed),
                "aux_mod": self.ui.sb_aux_mod.value(),
            })
        return {key: value if value > 0 else None for key, value in values.items()}

    def apply_data(self, data: dict, form_state: dict | None = None):
        """Восстанавливает значения базовых параметров из записи базы."""
        form_state = form_state or {}
        self.ui.cb_has_aux_hoist.setChecked(bool(form_state.get("has_aux_hoist")))
        meters_per_second = form_state.get("speed_unit") == "м/с"
        self.ui.pb_x60.setChecked(meters_per_second)

        mapping = {
            "cap": self.ui.dsb_cap,
            "aux_cap": self.ui.dsb_aux_cap,
            "mod": self.ui.sb_mod,
            "cap_mode": self.ui.sb_cap_mode,
            "bridge_mod": self.ui.sb_bridge_mod,
            "trolley_mod": self.ui.sb_trolley_mod,
            "aux_mod": self.ui.sb_aux_mod,
            "span": self.ui.dsb_span,
            "height": self.ui.dsb_height,
            "aux_height": self.ui.dsb_aux_height,
            "hoist_speed": self.ui.dsb_hoist_speed,
            "aux_hoist_speed": self.ui.dsb_aux_hoist_speed,
            "bridge_speed": self.ui.dsb_bridge_speed,
            "trolley_speed": self.ui.dsb_trolley_speed,
        }
        for key, widget in mapping.items():
            value = data.get(key)
            if value is None:
                value = 0
            elif key.endswith("speed") and meters_per_second:
                value = float(value) / 60
            widget.setValue(value)
        self.update_summary()

    def _emit_data_changed(self, *_):
        self.data_changed.emit(self.get_data())

    def apply_defaults(self, result_data: dict):
        """Применяет Crane-дефолты, оставляя поля без дефолтера как есть."""
        for key, widget in (
            ("bridge_mod", self.ui.sb_bridge_mod),
            ("trolley_mod", self.ui.sb_trolley_mod),
            ("aux_mod", self.ui.sb_aux_mod),
            ("aux_height", self.ui.dsb_aux_height),
            ("hoist_speed", self.ui.dsb_hoist_speed),
            ("aux_hoist_speed", self.ui.dsb_aux_hoist_speed),
            ("bridge_speed", self.ui.dsb_bridge_speed),
            ("trolley_speed", self.ui.dsb_trolley_speed),
        ):
            if key.startswith("aux_") and not self.ui.cb_has_aux_hoist.isChecked():
                continue
            value = result_data.get(key)
            if value is None:
                continue
            if key.endswith("speed") and self.ui.pb_x60.isChecked():
                value = float(value) / 60
            widget.setValue(value)
        crane_mode = result_data.get("mod")
        if crane_mode is not None:
            self.ui.sb_cap_mode.setValue(int(crane_mode))

    def _configure_crane_limits(self):
        fields = {
            "cap": self.ui.dsb_cap,
            "aux_cap": self.ui.dsb_aux_cap,
            "span": self.ui.dsb_span,
            "height": self.ui.dsb_height,
            "aux_height": self.ui.dsb_aux_height,
            "hoist_speed": self.ui.dsb_hoist_speed,
            "aux_hoist_speed": self.ui.dsb_aux_hoist_speed,
            "bridge_speed": self.ui.dsb_bridge_speed,
            "trolley_speed": self.ui.dsb_trolley_speed,
        }
        for key, widget in fields.items():
            minimum, maximum = FIELD_RANGES[key]
            widget.setRange(0, maximum)  # 0 is the UI's "not entered" sentinel.
            widget.setSpecialValueText("— не задано —")
            widget.setKeyboardTracking(False)
            widget.setToolTip(f"Границы Crane: {minimum:g}…{maximum:g}; 0 означает «не задано».")
            if key in SPEED_FIELDS:
                widget.setDecimals(2)
            elif key in {"cap", "aux_cap"}:
                widget.setDecimals(2)
            if key in SPEED_FIELDS:
                widget.valueChanged.connect(
                    lambda value, box=widget: self._clamp_speed_value(box, value)
                )
            else:
                widget.valueChanged.connect(
                    lambda value, box=widget, lower=minimum: self._clamp_optional_value(box, value, lower)
                )

        for key, widget in (("mod", self.ui.sb_mod), ("bridge_mod", self.ui.sb_bridge_mod),
                            ("trolley_mod", self.ui.sb_trolley_mod), ("aux_mod", self.ui.sb_aux_mod),
                            ("cap_mode", self.ui.sb_cap_mode)):
            minimum, maximum = FIELD_RANGES.get(key, FIELD_RANGES["mod"])
            widget.setRange(int(minimum), int(maximum))
            widget.setToolTip(f"Границы Crane: {int(minimum)}…{int(maximum)}.")

        self.ui.dsb_cap.valueChanged.connect(self._sync_aux_capacity_limit)
        self._sync_aux_capacity_limit()
        self._apply_speed_display_limits(self.ui.pb_x60.isChecked())

    def _sync_aux_capacity_limit(self, *_):
        reference = FIELD_MAX_REFERENCES.get("aux_cap", "cap")
        capacity = getattr(self.ui, "dsb_" + reference).value()
        maximum = FIELD_RANGES[reference][1]
        self.ui.dsb_aux_cap.setMaximum(min(capacity, maximum) if capacity > 0 else maximum)

    @staticmethod
    def _clamp_optional_value(widget, value: float, minimum: float):
        if 0 < value < minimum:
            widget.blockSignals(True)
            widget.setValue(minimum)
            widget.blockSignals(False)

    def _apply_speed_display_limits(self, meters_per_second: bool):
        minimum, maximum = FIELD_RANGES["hoist_speed"]
        divisor = 60.0 if meters_per_second else 1.0
        upper = maximum / divisor
        for box in self.speed_boxes:
            box.setRange(0, upper)
            box.setDecimals(2)
            box.setSpecialValueText("— не задано —")
            box.setToolTip(f"Границы Crane: {minimum:g}…{maximum:g} м/мин.")

    def _clamp_speed_value(self, widget, value: float):
        divisor = 60 if self.ui.pb_x60.isChecked() else 1
        minimum = FIELD_RANGES["hoist_speed"][0] / divisor
        if divisor == 60:
            minimum = max(minimum, 0.01)
        self._clamp_optional_value(widget, value, minimum)

    def _speed_for_crane(self, widget) -> float:
        value = widget.value()
        if value <= 0:
            return 0
        return value * 60 if self.ui.pb_x60.isChecked() else value

    # --- Работа с фреймворком crane (PtahProcessor) ---

    def _build_base_input_data(self) -> dict:
        """Формирует словарь для PtahProcessor из текущих базовых полей формы."""
        data = {item.name: None for item in crane.crane_ptah_template_dataset}

        cap_val = self.ui.dsb_cap.value()
        span_val = self.ui.dsb_span.value()
        height_val = self.ui.dsb_height.value()

        data["cap"] = cap_val if cap_val > 0 else None
        data["mod"] = self.ui.sb_mod.value()
        data["span"] = span_val if span_val > 0 else None
        data["height"] = height_val if height_val > 0 else None

        if self.ui.cb_has_aux_hoist.isChecked():
            aux_cap_val = self.ui.dsb_aux_cap.value()
            aux_height_val = self.ui.dsb_aux_height.value()
            data["aux_cap"] = aux_cap_val if aux_cap_val > 0 else None
            data["aux_height"] = aux_height_val if aux_height_val > 0 else None

        return data

    def _run_crane_processor(self, input_data: dict) -> dict | None:
        """Запускает расчёт умолчаний через PtahProcessor и обрабатывает ошибки валидации."""
        try:
            processor = crane.PP(crane.crane_ptah_template_dataset)
            processor.fit(input_data)
            processor.process()
            return processor.result_data
        except Exception as err:
            QMessageBox.warning(
                self,
                "Недостаточно данных или ошибка параметров",
                f"Не удалось вычислить значения по умолчанию:\n{err}",
            )
            return None

    def calculate_defaults(self) -> dict | None:
        """Вычисляет полный набор значений по текущим основным параметрам."""
        input_data = self._build_base_input_data()
        input_data["bridge_mod"] = self.ui.sb_bridge_mod.value()
        input_data["trolley_mod"] = self.ui.sb_trolley_mod.value()
        if self.ui.cb_has_aux_hoist.isChecked():
            input_data["aux_mod"] = self.ui.sb_aux_mod.value()
        return self._run_crane_processor(input_data)

    # --- Фильтр событий для заголовков QGroupBox ---

    def _is_groupbox_title_hovered(self, group_box: QGroupBox, pos) -> bool:
        """Проверяет, находятся ли координаты курсора внутри области заголовка QGroupBox."""
        opt = QStyleOptionGroupBox()
        group_box.initStyleOption(opt)
        title_rect = group_box.style().subControlRect(
            QStyle.ComplexControl.CC_GroupBox,
            opt,
            QStyle.SubControl.SC_GroupBoxLabel,
            group_box,
        )
        return title_rect.contains(pos)

    def eventFilter(self, watched, event):
        if watched in self.groupbox_dblclick_handlers:
            if event.type() == QEvent.Type.MouseMove:
                if self._is_groupbox_title_hovered(watched, event.position().toPoint()):
                    watched.setCursor(Qt.CursorShape.PointingHandCursor)
                else:
                    watched.unsetCursor()

            elif event.type() == QEvent.Type.MouseButtonDblClick:
                if (
                    event.button() == Qt.MouseButton.LeftButton
                    and self._is_groupbox_title_hovered(watched, event.position().toPoint())
                ):
                    handler = self.groupbox_dblclick_handlers[watched]
                    handler()
                    return True

        return super().eventFilter(watched, event)

    # --- Обработчики двойного клика по заголовкам ---

    def on_modes_title_dblclicked(self):
        """Заполняет режимы механизмов по умолчанию через фреймворк crane."""
        input_data = self._build_base_input_data()
        input_data["bridge_mod"] = None
        input_data["trolley_mod"] = None
        input_data["aux_mod"] = None

        result = self._run_crane_processor(input_data)
        if not result:
            return

        crane_mod = result.get("mod", self.ui.sb_mod.value())
        self.ui.sb_cap_mode.setValue(int(crane_mod))

        if result.get("bridge_mod") is not None:
            self.ui.sb_bridge_mod.setValue(int(result["bridge_mod"]))

        if result.get("trolley_mod") is not None:
            self.ui.sb_trolley_mod.setValue(int(result["trolley_mod"]))

        if self.ui.cb_has_aux_hoist.isChecked() and result.get("aux_mod") is not None:
            self.ui.sb_aux_mod.setValue(int(result["aux_mod"]))

    def on_speeds_title_dblclicked(self):
        """Заполняет скорости механизмов по умолчанию из таблиц crane (в м/мин)."""
        if self.ui.pb_x60.isChecked():
            self.ui.pb_x60.setChecked(False)

        input_data = self._build_base_input_data()
        input_data["bridge_mod"] = self.ui.sb_bridge_mod.value()
        input_data["trolley_mod"] = self.ui.sb_trolley_mod.value()
        if self.ui.cb_has_aux_hoist.isChecked():
            input_data["aux_mod"] = self.ui.sb_aux_mod.value()

        input_data["hoist_speed"] = None
        input_data["aux_hoist_speed"] = None
        input_data["bridge_speed"] = None
        input_data["trolley_speed"] = None

        result = self._run_crane_processor(input_data)
        if not result:
            return

        if result.get("hoist_speed") is not None:
            self.ui.dsb_hoist_speed.setValue(float(result["hoist_speed"]))

        if result.get("bridge_speed") is not None:
            self.ui.dsb_bridge_speed.setValue(float(result["bridge_speed"]))

        if result.get("trolley_speed") is not None:
            self.ui.dsb_trolley_speed.setValue(float(result["trolley_speed"]))

        if self.ui.cb_has_aux_hoist.isChecked() and result.get("aux_hoist_speed") is not None:
            self.ui.dsb_aux_hoist_speed.setValue(float(result["aux_hoist_speed"]))

    def on_capacity_title_dblclicked(self):
        input_data = self._build_base_input_data()
        input_data["cap"] = None
        if self.ui.cb_has_aux_hoist.isChecked():
            input_data["aux_cap"] = None
        result = self._run_crane_processor(input_data)
        if not result:
            return
        for key, widget in (("cap", self.ui.dsb_cap), ("aux_cap", self.ui.dsb_aux_cap)):
            if key == "aux_cap" and not self.ui.cb_has_aux_hoist.isChecked():
                continue
            if result.get(key) is not None:
                widget.setValue(float(result[key]))

    def on_span_title_dblclicked(self):
        input_data = self._build_base_input_data()
        input_data["span"] = None
        result = self._run_crane_processor(input_data)
        if result and result.get("span") is not None:
            self.ui.dsb_span.setValue(float(result["span"]))

    def on_heights_title_dblclicked(self):
        input_data = self._build_base_input_data()
        input_data["height"] = None
        if self.ui.cb_has_aux_hoist.isChecked():
            input_data["aux_height"] = None
        result = self._run_crane_processor(input_data)
        if not result:
            return
        for key, widget in (("height", self.ui.dsb_height), ("aux_height", self.ui.dsb_aux_height)):
            if key == "aux_height" and not self.ui.cb_has_aux_hoist.isChecked():
                continue
            if result.get(key) is not None:
                widget.setValue(float(result[key]))

    # --- Остальные обработчики формы ---

    def on_crane_mode_changed(self, value: int):
        for box in self.machinery_mode_boxes:
            box.blockSignals(True)
            box.setValue(value)
            box.blockSignals(False)
        self.update_summary()

    def on_aux_hoist_toggled(self, checked: bool):
        for widget in self.aux_widgets:
            widget.setEnabled(checked)

        if checked:
            self.ui.sb_aux_mod.blockSignals(True)
            self.ui.sb_aux_mod.setValue(self.ui.sb_mod.value())
            self.ui.sb_aux_mod.blockSignals(False)

        self.update_summary()

    def on_x60_toggled(self, checked: bool):
        factor = (1.0 / 60.0) if checked else 60.0

        for box in self.speed_boxes:
            box.setMaximum(FIELD_RANGES["hoist_speed"][1] * 60)
            box.blockSignals(True)
            converted = round(box.value() * factor, 2)
            if box.value() > 0 and converted == 0:
                converted = 0.01
            box.setValue(converted)
            box.blockSignals(False)

        self._apply_speed_display_limits(checked)

        if checked:
            self.ui.pb_x60.setText("all × 60")
        else:
            self.ui.pb_x60.setText("all / 60")

        self.update_summary()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BaseCraneParametersWidget()
    window.show()
    sys.exit(app.exec())
