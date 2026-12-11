"""Выбор стандартов из Excel-каталогов, доступных модулю crane."""

from html import escape

from PySide6.QtCore import QEvent, Qt, Signal
from PySide6.QtWidgets import QComboBox, QGroupBox, QWidget

from crane import crane

from ..forms.ui_crane_standards_form import Ui_CraneStandardsForm


class CraneStandardsWidget(QWidget):
    defaults_requested = Signal(str)
    data_changed = Signal(dict)

    FIELD_FOLDERS = {
        "std_hook": "hooks_/", "std_rope": "ropes_/", "std_hoist_red": "reductors_/",
        "std_hoist_mot": "motors_/", "std_hoist_brake": "brakes_/",
        "aux_std_hook": "hooks_/", "aux_std_rope": "ropes_/", "aux_std_hoist_red": "reductors_/",
        "aux_std_hoist_mot": "motors_/", "aux_std_hoist_brake": "brakes_/",
        "std_bridge_red": "reductors_/", "std_bridge_mot": "motors_/",
    }
    GROUP_FIELDS = {
        "bridge": ("gb_bridge_standards", ("std_bridge_red", "std_bridge_mot")),
        "main": ("gb_main_hoist_standards", ("std_hook", "std_rope", "std_hoist_red", "std_hoist_mot", "std_hoist_brake")),
        "aux": ("gb_aux_hoist_standards", ("aux_std_hook", "aux_std_rope", "aux_std_hoist_red", "aux_std_hoist_mot", "aux_std_hoist_brake")),
    }

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_CraneStandardsForm()
        self.ui.setupUi(self)
        self.combos = {}
        self.group_defaults = {}
        for field, folder in self.FIELD_FOLDERS.items():
            combo = getattr(self.ui, "cb_" + field)
            self.combos[field] = combo
            combo.addItem("— не задано —", None)
            try:
                names = crane.std_dic(folder)
            except Exception:
                names = {}
            for name in sorted(names, key=str.casefold):
                combo.addItem(name, name)
            combo.currentIndexChanged.connect(self._changed)
        for group, (box_name, _) in self.GROUP_FIELDS.items():
            box = getattr(self.ui, box_name)
            self.group_defaults[box] = group
            box.installEventFilter(self)
            box.setMouseTracking(True)
        self.set_aux_hoist_enabled(False)

    def set_aux_hoist_enabled(self, enabled: bool):
        self.ui.gb_aux_hoist_standards.setEnabled(enabled)
        self._changed()

    def get_data(self) -> dict:
        result = {}
        for field, combo in self.combos.items():
            name = combo.currentData()
            if field.startswith("aux_") and not self.ui.gb_aux_hoist_standards.isEnabled():
                name = None
            result[field] = {"name": name, "path": self.FIELD_FOLDERS[field]} if name else None
        return result

    def apply_defaults(self, result_data: dict, group: str):
        if group not in self.GROUP_FIELDS:
            return
        for field in self.GROUP_FIELDS[group][1]:
            value = result_data.get(field)
            name = value.get("name") if isinstance(value, dict) else value
            if name:
                index = self.combos[field].findData(name)
                if index >= 0:
                    self.combos[field].setCurrentIndex(index)

    def apply_data(self, data: dict):
        """Восстанавливает выбранные стандарты по их сохранённым именам."""
        for field, combo in self.combos.items():
            value = data.get(field)
            name = value.get("name") if isinstance(value, dict) else value
            index = combo.findData(name) if name else 0
            combo.setCurrentIndex(index if index >= 0 else 0)

    def _changed(self, *_):
        self.data_changed.emit(self.get_data())
        rows = []
        for group, (box_name, fields) in self.GROUP_FIELDS.items():
            box = getattr(self.ui, box_name)
            if not box.isEnabled():
                continue
            items = [
                f"<li>{escape(getattr(self.ui, 'lb_' + field).text())}: "
                f"<b>{escape(self.combos[field].currentText())}</b></li>"
                for field in fields if self.combos[field].currentData()
            ]
            if items:
                rows.append(f"<h4>{escape(box.title())}</h4><ul>{''.join(items)}</ul>")
        if hasattr(self.ui, "tb_crane_standards"):
            self.ui.tb_crane_standards.setHtml("<h3>Выбранные стандарты</h3>" + "".join(rows))

    def eventFilter(self, watched, event):
        if watched in self.group_defaults:
            if event.type() == QEvent.Type.MouseMove:
                if event.position().y() < 24:
                    watched.setCursor(Qt.CursorShape.PointingHandCursor)
                else:
                    watched.unsetCursor()
            elif event.type() == QEvent.Type.MouseButtonDblClick and event.button() == Qt.MouseButton.LeftButton and event.position().y() < 24:
                self.defaults_requested.emit(self.group_defaults[watched])
                return True
        return super().eventFilter(watched, event)
