"""Выбор стандартов оборудования из Excel-справочников пакета crane."""

from html import escape

from PySide6.QtCore import QEvent, Qt, Signal
from PySide6.QtWidgets import (
    QApplication,
    QGroupBox,
    QStyle,
    QStyleOptionGroupBox,
    QWidget,
)

from crane import crane

from ..forms.ui_additional_parameters_form import Ui_AdditionalParametersForm


class AdditionalParametersWidget(QWidget):
    defaults_requested = Signal(str)
    data_changed = Signal(dict)

    STANDARD_FIELDS = {
        "std_hook": ("cb_main_hook", "hooks_/"),
        "std_rope": ("cb_main_rope", "ropes_/"),
        "std_hoist_red": ("cb_main_reducer", "reductors_/"),
        "std_hoist_mot": ("cb_main_motor", "motors_/"),
        "std_hoist_brake": ("cb_main_brake", "brakes_/"),
        "aux_std_hook": ("cb_aux_hook", "hooks_/"),
        "aux_std_rope": ("cb_aux_rope", "ropes_/"),
        "aux_std_hoist_red": ("cb_aux_reducer", "reductors_/"),
        "aux_std_hoist_mot": ("cb_aux_motor", "motors_/"),
        "aux_std_hoist_brake": ("cb_aux_brake", "brakes_/"),
        "std_bridge_red": ("cb_bridge_reducer", "reductors_/"),
        "std_bridge_mot": ("cb_bridge_motor", "motors_/"),
    }

    DEFAULT_FIELDS = {
        "main": (
            "std_hook", "std_rope", "std_hoist_red", "std_hoist_mot",
            "std_hoist_brake",
        ),
        "aux": (
            "aux_std_hook", "aux_std_rope", "aux_std_hoist_red",
            "aux_std_hoist_mot", "aux_std_hoist_brake",
        ),
        "bridge": ("std_bridge_red", "std_bridge_mot"),
    }

    FIELD_LABELS = {
        "std_hook": "Крюк",
        "std_rope": "Канат",
        "std_hoist_red": "Редуктор",
        "std_hoist_mot": "Двигатель",
        "std_hoist_brake": "Тормоз",
        "aux_std_hook": "Крюк",
        "aux_std_rope": "Канат",
        "aux_std_hoist_red": "Редуктор",
        "aux_std_hoist_mot": "Двигатель",
        "aux_std_hoist_brake": "Тормоз",
        "std_bridge_red": "Редуктор",
        "std_bridge_mot": "Двигатель",
    }

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_AdditionalParametersForm()
        self.ui.setupUi(self)

        self.combos = {}
        for field_name, (widget_name, folder) in self.STANDARD_FIELDS.items():
            combo = getattr(self.ui, widget_name)
            self.combos[field_name] = combo
            self._load_standards(combo, folder)
            combo.currentIndexChanged.connect(self._emit_data_changed)
            combo.currentIndexChanged.connect(self.update_summary)

        self.groupbox_defaults = {
            self.ui.gb_main_hoist: "main",
            self.ui.gb_aux_hoist: "aux",
            self.ui.gb_bridge: "bridge",
        }
        for group_box in self.groupbox_defaults:
            group_box.installEventFilter(self)
            group_box.setMouseTracking(True)

        self.update_summary()

    @staticmethod
    def _load_standards(combo, folder: str):
        combo.clear()
        combo.addItem("— не задано —", None)
        standards = crane.std_dic(folder)
        for standard_name in sorted(standards, key=str.casefold):
            combo.addItem(standard_name, standard_name)

    def set_aux_hoist_enabled(self, enabled: bool):
        self.ui.gb_aux_hoist.setEnabled(enabled)
        self.update_summary()

    def get_data(self) -> dict:
        """Возвращает стандарты в формате, который ожидает CraneProcessor."""
        data = {}
        for field_name, (_, folder) in self.STANDARD_FIELDS.items():
            combo = self.combos[field_name]
            standard_name = combo.currentData()
            if field_name.startswith("aux_") and not self.ui.gb_aux_hoist.isEnabled():
                standard_name = None
            data[field_name] = (
                {"name": standard_name, "path": folder}
                if standard_name
                else None
            )
        return data

    def apply_defaults(self, result_data: dict, group: str | None = None):
        """Выбирает стандарты по умолчанию для указанной группы или всех групп."""
        fields = (
            self.DEFAULT_FIELDS[group]
            if group is not None
            else tuple(self.combos)
        )
        for field_name in fields:
            combo = self.combos[field_name]
            value = result_data.get(field_name)
            if not isinstance(value, dict):
                continue
            index = combo.findData(value.get("name"))
            if index >= 0:
                combo.setCurrentIndex(index)

    def update_summary(self, *_):
        """Показывает выбранные стандарты в текстовом браузере формы."""
        sections = [
            ("Главный подъём", self.DEFAULT_FIELDS["main"]),
        ]
        if self.ui.gb_aux_hoist.isEnabled():
            sections.append(("Вспомогательный подъём", self.DEFAULT_FIELDS["aux"]))
        sections.append(("Передвижение моста", self.DEFAULT_FIELDS["bridge"]))

        section_html = []
        for title, field_names in sections:
            rows = []
            for field_name in field_names:
                selected = self.combos[field_name].currentData()
                value = escape(str(selected)) if selected else "<i>не выбран</i>"
                rows.append(
                    f"<li>{self.FIELD_LABELS[field_name]}: <b>{value}</b></li>"
                )
            section_html.append(f"<h4>{title}</h4><ul>{''.join(rows)}</ul>")

        html = """
        <style>
            h3 { margin-bottom: 6px; color: #1f3a52; }
            h4 { margin-top: 10px; margin-bottom: 4px; color: #2c4d6b; }
            ul { margin-top: 0; margin-bottom: 6px; padding-left: 20px; }
        </style>
        <h3>Выбранные стандарты</h3>
        """ + "".join(section_html)
        self.ui.tb_additional_parameters.setHtml(html)

    @staticmethod
    def _title_rect(group_box: QGroupBox):
        option = QStyleOptionGroupBox()
        group_box.initStyleOption(option)
        return group_box.style().subControlRect(
            QStyle.ComplexControl.CC_GroupBox,
            option,
            QStyle.SubControl.SC_GroupBoxLabel,
            group_box,
        )

    def eventFilter(self, watched, event):
        if watched in self.groupbox_defaults:
            if event.type() == QEvent.Type.MouseMove:
                if self._title_rect(watched).contains(event.position().toPoint()):
                    watched.setCursor(Qt.CursorShape.PointingHandCursor)
                else:
                    watched.unsetCursor()
            elif (
                event.type() == QEvent.Type.MouseButtonDblClick
                and event.button() == Qt.MouseButton.LeftButton
                and self._title_rect(watched).contains(event.position().toPoint())
            ):
                self.defaults_requested.emit(self.groupbox_defaults[watched])
                return True
        return super().eventFilter(watched, event)

    def _emit_data_changed(self, *_):
        self.data_changed.emit(self.get_data())


if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)
    window = AdditionalParametersWidget()
    window.show()
    sys.exit(app.exec())
