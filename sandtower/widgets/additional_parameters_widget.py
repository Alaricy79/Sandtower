"""Числовые и логические параметры моста, лебёдок и тележек."""

from PySide6.QtCore import QEvent, Qt, Signal
from pathlib import Path
from PySide6.QtWidgets import QCheckBox, QComboBox, QDoubleSpinBox, QGroupBox, QSpinBox, QStyle, QStyleOptionGroupBox, QWidget

from ..forms.ui_additional_parameters_form import Ui_AdditionalParametersForm
from .crane_catalogs import load_crane_catalog, load_crane_rail_names
from .crane_constraints import FIELD_OPTIONS, FIELD_RANGES, INTEGER_MAX


class AdditionalParametersWidget(QWidget):
    defaults_requested = Signal(str)
    data_changed = Signal(dict)

    GROUPS = {
        "bridge": ("gb_bridge_parameters", ("qnt_bridge_wheel", "qnt_bridge_drive")),
        "main": ("gb_main_hoist", ("n_ropes", "n_drum", "qnt_drums", "qnt_red", "qnt_mot", "qnt_brake", "qnt_hooks", "drum_diam", "gripperty")),
        "aux": ("gb_aux_hoist", ("aux_n_ropes", "aux_n_drum", "aux_qnt_drums", "aux_qnt_red", "aux_qnt_mot", "aux_qnt_brake", "aux_qnt_hooks", "aux_drum_diam", "aux_gripperty", "is_aux_trolley", "aux_trolley_speed", "aux_qnt_trolley_wheel", "aux_qnt_trolley_drive", "aux_trolley_mod")),
        "trolley": ("gb_trolley_parameters", ("qnt_trolley_wheel", "qnt_trolley_drive", "trolley_rail")),
    }
    BOOL_FIELDS = {"gripperty", "aux_gripperty", "is_aux_trolley"}
    TEXT_FIELDS = {"trolley_rail"}
    DIAMETER_FIELDS = {"drum_diam", "aux_drum_diam"}
    ENUM_FIELDS = set(FIELD_OPTIONS)
    AUX_TROLLEY_FIELDS = (
        "aux_trolley_speed",
        "aux_qnt_trolley_wheel",
        "aux_qnt_trolley_drive",
        "aux_trolley_mod",
    )

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_AdditionalParametersForm()
        self.ui.setupUi(self)
        self._load_drum_diameters()
        self._load_trolley_rails()
        self.group_defaults = {}
        self.field_widgets = {}
        for group, (box_name, fields) in self.GROUPS.items():
            box = getattr(self.ui, box_name)
            self.group_defaults[box] = group
            box.installEventFilter(self)
            box.setMouseTracking(True)
            for key in fields:
                prefix = "cb_" if key in self.BOOL_FIELDS | self.TEXT_FIELDS | self.DIAMETER_FIELDS | self.ENUM_FIELDS else ("dsb_" if key.endswith("speed") else "sb_")
                widget = getattr(self.ui, prefix + key)
                self.field_widgets[key] = widget
                if key in self.DIAMETER_FIELDS:
                    widget.clear()
                    widget.addItem("— не задано —", None)
                    minimum, maximum = FIELD_RANGES[key]
                    for diameter in self.drum_diameters:
                        if not minimum <= diameter <= maximum:
                            continue
                        widget.addItem(str(diameter), diameter)
                    widget.setToolTip(f"Crane: {minimum:g}…{maximum:g} мм; варианты заданы в crane_config.json.")
                elif key in self.ENUM_FIELDS:
                    widget.clear()
                    widget.addItem("— не задано —", None)
                    for option in FIELD_OPTIONS[key]:
                        widget.addItem(str(option), option)
                elif key in FIELD_RANGES:
                    minimum, maximum = FIELD_RANGES[key]
                    widget.setRange(0, maximum)
                    widget.setSpecialValueText("— не задано —")
                    if isinstance(widget, QDoubleSpinBox):
                        widget.setKeyboardTracking(False)
                        if key.endswith("speed"):
                            widget.setDecimals(2)
                    widget.setToolTip(f"Границы Crane: {minimum:g}…{maximum:g}; 0 означает «не задано».")
                    widget.valueChanged.connect(
                        lambda value, box=widget, lower=minimum: self._clamp_optional_value(box, value, lower)
                    )
                elif isinstance(widget, QSpinBox):
                    widget.setRange(0, INTEGER_MAX)
                    widget.setSpecialValueText("— не задано —")
                signal = widget.currentTextChanged if isinstance(widget, QComboBox) else widget.toggled if isinstance(widget, QCheckBox) else widget.valueChanged
                signal.connect(self._emit_data_changed)
        self.ui.cb_is_aux_trolley.toggled.connect(self.set_aux_trolley_enabled)
        self.set_aux_trolley_enabled(self.ui.cb_is_aux_trolley.isChecked())
        self.set_aux_hoist_enabled(False)

    def set_aux_trolley_enabled(self, enabled: bool):
        """Активирует параметры собственной вспомогательной тележки только по флажку."""
        for key in self.AUX_TROLLEY_FIELDS:
            getattr(self.ui, self._widget_name(key)).setEnabled(enabled)
            getattr(self.ui, "lb_" + key).setEnabled(enabled)
        self._emit_data_changed()

    @staticmethod
    def _clamp_optional_value(widget, value: float, minimum: float):
        if 0 < value < minimum:
            widget.blockSignals(True)
            widget.setValue(minimum)
            widget.blockSignals(False)

    @classmethod
    def _widget_name(cls, key: str) -> str:
        if key in cls.ENUM_FIELDS:
            prefix = "cb_"
        else:
            prefix = "dsb_" if key.endswith("speed") else "sb_"
        return prefix + key

    def _load_drum_diameters(self):
        config_path = Path(__file__).resolve().parents[1] / "configs" / "crane_config.json"
        try:
            import json
            data = json.loads(config_path.read_text(encoding="utf-8"))
            self.drum_diameters = [int(value) for value in data.get("drum_diameters", [])]
        except (OSError, ValueError, TypeError):
            self.drum_diameters = []

    def _load_trolley_rails(self):
        """Загружает названия рельсов из Crane/crane_utils/RailsAll.xlsx."""
        self.ui.cb_trolley_rail.clear()
        self.ui.cb_trolley_rail.addItem("— не задано —", None)
        for name in load_crane_catalog("trolley_rail"):
            self.ui.cb_trolley_rail.addItem(name, name)

    def set_aux_hoist_enabled(self, enabled: bool):
        self.ui.gb_aux_hoist.setEnabled(enabled)
        self._emit_data_changed()

    def get_data(self) -> dict:
        data = {}
        for key, widget in self.field_widgets.items():
            if key.startswith("aux_") or key == "is_aux_trolley":
                if not self.ui.gb_aux_hoist.isEnabled():
                    continue
            if key in self.AUX_TROLLEY_FIELDS and not self.ui.cb_is_aux_trolley.isChecked():
                data[key] = None
                continue
            if isinstance(widget, QCheckBox):
                value = widget.isChecked()
            elif isinstance(widget, QComboBox):
                if key in self.DIAMETER_FIELDS | self.ENUM_FIELDS:
                    value = widget.currentData()
                elif key in self.TEXT_FIELDS:
                    value = widget.currentData()
                else:
                    value = widget.currentText().strip() or None
            else:
                value = widget.value()
                if value == 0:
                    value = None
            data[key] = value
        return data

    def apply_defaults(self, result_data: dict, group: str):
        if group not in self.GROUPS:
            return
        _, keys = self.GROUPS[group]
        for key in keys:
            widget = self.field_widgets[key]
            value = result_data.get(key)
            if value is None:
                continue
            if key in self.AUX_TROLLEY_FIELDS and not self.ui.cb_is_aux_trolley.isChecked():
                continue
            if isinstance(widget, QCheckBox):
                widget.setChecked(bool(value))
            elif isinstance(widget, QComboBox):
                index = widget.findData(value) if key in self.DIAMETER_FIELDS | self.ENUM_FIELDS else widget.findText(str(value))
                if index >= 0:
                    widget.setCurrentIndex(index)
            else:
                widget.setValue(value)

    def apply_data(self, data: dict):
        """Восстанавливает все дополнительные параметры из записи базы."""
        if "is_aux_trolley" in data and data["is_aux_trolley"] is not None:
            self.ui.cb_is_aux_trolley.setChecked(bool(data["is_aux_trolley"]))
        for key, widget in self.field_widgets.items():
            value = data.get(key)
            if isinstance(widget, QCheckBox):
                widget.setChecked(bool(value))
            elif isinstance(widget, QComboBox):
                index = widget.findData(value)
                if index < 0 and value is not None:
                    index = widget.findText(str(value))
                widget.setCurrentIndex(index if index >= 0 else 0)
            else:
                widget.setValue(0 if value is None else value)

    def _emit_data_changed(self, *_):
        self.data_changed.emit(self.get_data())

    def eventFilter(self, watched, event):
        if watched in self.group_defaults:
            option = QStyleOptionGroupBox()
            watched.initStyleOption(option)
            title_rect = watched.style().subControlRect(
                QStyle.ComplexControl.CC_GroupBox,
                option,
                QStyle.SubControl.SC_GroupBoxLabel,
                watched,
            )
            if event.type() == QEvent.Type.MouseMove:
                if title_rect.contains(event.position().toPoint()):
                    watched.setCursor(Qt.CursorShape.PointingHandCursor)
                else:
                    watched.unsetCursor()
            elif (event.type() == QEvent.Type.MouseButtonDblClick
                  and event.button() == Qt.MouseButton.LeftButton
                  and title_rect.contains(event.position().toPoint())):
                self.defaults_requested.emit(self.group_defaults[watched])
                return True
        return super().eventFilter(watched, event)
