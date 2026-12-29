import sys
from typing import Any, Dict, List, Optional
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor, QKeyEvent
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)


class BaseCellEditor:
    """Базовый миксин для унификации работы с редакторами разных типов."""

    def get_value(self) -> Any:
        raise NotImplementedError

    def set_value(self, value: Any) -> None:
        raise NotImplementedError

    def is_empty(self) -> bool:
        val = self.get_value()
        return val is None or val == ""


class NullableDoubleSpinBox(QDoubleSpinBox, BaseCellEditor):
    """Поле для float, где очистка текста возвращает None, а не 0.0."""

    valueCommitted = Signal()

    def __init__(self, decimals: int = 2, min_val: float = -1e9, max_val: float = 1e9, parent=None):
        super().__init__(parent)
        self.setDecimals(decimals)
        self.setRange(min_val, max_val)
        self.setSpecialValueText("")
        self.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        self._is_null = True
        self.lineEdit().clear()
        self.lineEdit().textEdited.connect(self._on_text_edited)

    def _on_text_edited(self, text: str):
        self._is_null = (text.strip() == "")

    def wheelEvent(self, event):
        event.ignore()

    def keyPressEvent(self, event: QKeyEvent):
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.interpretText()
            self.valueCommitted.emit()
            return
        if event.key() in (Qt.Key.Key_Backspace, Qt.Key.Key_Delete):
            if len(self.lineEdit().text()) <= 1 or self.lineEdit().selectedText() == self.lineEdit().text():
                self.set_value(None)
                self.valueChanged.emit(0.0)
                return
        super().keyPressEvent(event)

    def get_value(self) -> Optional[float]:
        if self._is_null or self.lineEdit().text().strip() == "":
            return None
        return round(self.value(), self.decimals())

    def set_value(self, value: Any) -> None:
        self.blockSignals(True)
        if value is None or value == "":
            self._is_null = True
            self.setValue(self.minimum())
            self.lineEdit().clear()
        else:
            self._is_null = False
            self.setValue(float(value))
        self.blockSignals(False)


class NullableIntSpinBox(QSpinBox, BaseCellEditor):
    """Поле для int с поддержкой None."""

    valueCommitted = Signal()

    def __init__(self, min_val: int = -1_000_000_000, max_val: int = 1_000_000_000, parent=None):
        super().__init__(parent)
        self.setRange(min_val, max_val)
        self.setButtonSymbols(QSpinBox.ButtonSymbols.NoButtons)
        self._is_null = True
        self.lineEdit().clear()
        self.lineEdit().textEdited.connect(self._on_text_edited)

    def _on_text_edited(self, text: str):
        self._is_null = (text.strip() == "")

    def wheelEvent(self, event):
        event.ignore()

    def keyPressEvent(self, event: QKeyEvent):
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.interpretText()
            self.valueCommitted.emit()
            return
        if event.key() in (Qt.Key.Key_Backspace, Qt.Key.Key_Delete):
            if len(self.lineEdit().text()) <= 1 or self.lineEdit().selectedText() == self.lineEdit().text():
                self.set_value(None)
                self.valueChanged.emit(0)
                return
        super().keyPressEvent(event)

    def get_value(self) -> Optional[int]:
        if self._is_null or self.lineEdit().text().strip() == "":
            return None
        return self.value()

    def set_value(self, value: Any) -> None:
        self.blockSignals(True)
        if value is None or value == "":
            self._is_null = True
            self.setValue(self.minimum())
            self.lineEdit().clear()
        else:
            self._is_null = False
            self.setValue(int(value))
        self.blockSignals(False)
class ChoiceCellEditor(QComboBox, BaseCellEditor):
    """Выпадающий список для режимов работы, ГОСТов и т.д."""

    valueCommitted = Signal()

    def __init__(self, choices: List[str], parent=None):
        super().__init__(parent)
        if "" not in choices:
            choices = [""] + list(choices)
        self.addItems(choices)

    def wheelEvent(self, event):
        event.ignore()

    def keyPressEvent(self, event: QKeyEvent):
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.valueCommitted.emit()
            return
        super().keyPressEvent(event)

    def get_value(self) -> Optional[str]:
        txt = self.currentText().strip()
        return txt if txt != "" else None

    def set_value(self, value: Any) -> None:
        self.blockSignals(True)
        if value is None or str(value) == "":
            self.setCurrentIndex(0)
        else:
            idx = self.findText(str(value))
            if idx >= 0:
                self.setCurrentIndex(idx)
            else:
                self.addItem(str(value))
                self.setCurrentText(str(value))
        self.blockSignals(False)


class TextCellEditor(QLineEdit, BaseCellEditor):
    """Текстовый редактор для марок стали, комментариев и строк."""

    valueCommitted = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFrame(False)

    def keyPressEvent(self, event: QKeyEvent):
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.valueCommitted.emit()
            return
        super().keyPressEvent(event)

    def get_value(self) -> Optional[str]:
        txt = self.text().strip()
        return txt if txt != "" else None

    def set_value(self, value: Any) -> None:
        self.blockSignals(True)
        self.setText("" if value is None else str(value))
        self.blockSignals(False)


class BoolCellEditor(QWidget, BaseCellEditor):
    """Чекбокс по центру ячейки для логических параметров."""

    toggled = Signal(bool)
    valueCommitted = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.checkbox = QCheckBox()
        layout.addWidget(self.checkbox)
        self.checkbox.toggled.connect(self.toggled.emit)

    def get_value(self) -> bool:
        return self.checkbox.isChecked()

    def set_value(self, value: Any) -> None:
        self.checkbox.blockSignals(True)
        self.checkbox.setChecked(bool(value))
        self.checkbox.blockSignals(False)

    def is_empty(self) -> bool:
        return not self.checkbox.isChecked()


class StrictnessEditor(QComboBox):
    """Выпадающий список уровня жесткости требования от 1 до 3 с цветовой индикацией."""

    strictnessChanged = Signal(object)

    ITEMS = [
        (None, "—"),
        (1, "1 — Обязательно"),
        (2, "2 — Обсуждаемо"),
        (3, "3 — На усмотрение"),
    ]

    STYLES = {
        None: "QComboBox { color: #888888; background-color: #FFFFFF; }",
        1: "QComboBox { color: #8B1A1A; background-color: #FDECEA; font-weight: bold; }",
        2: "QComboBox { color: #7A4F01; background-color: #FEF5E7; font-weight: bold; }",
        3: "QComboBox { color: #1B4F72; background-color: #EBF5FB; }",
    }

    def __init__(self, parent=None):
        super().__init__(parent)
        for code, label in self.ITEMS:
            self.addItem(label, userData=code)
        self.currentIndexChanged.connect(self._on_index_changed)
        self._apply_style(None)

    def wheelEvent(self, event):
        event.ignore()

    def _on_index_changed(self):
        val = self.get_strictness()
        self._apply_style(val)
        self.strictnessChanged.emit(val)

    def _apply_style(self, val: Optional[int]):
        self.setStyleSheet(self.STYLES.get(val, self.STYLES[None]))

    def get_strictness(self) -> Optional[int]:
        return self.currentData()

    def set_strictness(self, value: Optional[int]) -> None:
        self.blockSignals(True)
        idx = self.findData(value)
        if idx < 0:
            idx = 0
        self.setCurrentIndex(idx)
        self._apply_style(self.currentData())
        self.blockSignals(False)
class SearchLineEdit(QLineEdit):
    """Строка поиска, умеющая передавать фокус вниз в таблицу по Enter или стрелке вниз."""

    jumpToTableRequested = Signal()

    def keyPressEvent(self, event: QKeyEvent):
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter, Qt.Key.Key_Down):
            self.jumpToTableRequested.emit()
            return
        super().keyPressEvent(event)


class ParametersTableWidget(QWidget):
    """Переиспользуемый табличный виджет для быстрого ввода параметров из ТЗ."""

    parameterChanged = Signal(str, dict)

    COLOR_FILLED = QColor("#EBF7EE")
    COLOR_EMPTY = QColor("#FFFFFF")

    def __init__(self, parent=None):
        super().__init__(parent)
        self._schema: List[Dict[str, Any]] = []
        self._schema_by_key: Dict[str, Dict[str, Any]] = {}
        self._row_by_key: Dict[str, int] = {}
        self._editor_by_key: Dict[str, BaseCellEditor] = {}
        self._strictness_by_key: Dict[str, StrictnessEditor] = {}
        self._search_meta: List[str] = []
        self._tags_by_row: List[set] = []

        self._init_ui()

    def _init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(6)

        top_bar = QHBoxLayout()
        top_bar.setSpacing(8)

        self.search_input = SearchLineEdit()
        self.search_input.setPlaceholderText("Поиск параметра (напр.: диам, барабан, режим, кВт)...")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(self._apply_filters)
        self.search_input.jumpToTableRequested.connect(self._focus_first_visible_editor)

        self.tag_combo = QComboBox()
        self.tag_combo.setMinimumWidth(190)
        self.tag_combo.currentIndexChanged.connect(self._apply_filters)

        self.strictness_filter = QComboBox()
        self.strictness_filter.addItem("Любая жесткость", userData=None)
        self.strictness_filter.addItem("1 — Обязательно", userData=1)
        self.strictness_filter.addItem("2 — Обсуждаемо", userData=2)
        self.strictness_filter.addItem("3 — На усмотрение", userData=3)
        self.strictness_filter.currentIndexChanged.connect(self._apply_filters)

        self.only_empty_cb = QCheckBox("Только пустые")
        self.only_empty_cb.toggled.connect(self._apply_filters)

        self.progress_label = QLabel("Заполнено: 0 / 0")
        self.progress_label.setStyleSheet("color: #555; font-weight: bold;")

        top_bar.addWidget(self.search_input, stretch=2)
        top_bar.addWidget(self.tag_combo, stretch=1)
        top_bar.addWidget(self.strictness_filter)
        top_bar.addWidget(self.only_empty_cb)
        top_bar.addWidget(self.progress_label)

        main_layout.addLayout(top_bar)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels([
            "Параметр",
            "Значение",
            "Ед. изм.",
            "Жесткость",
            "Категории (теги)",
        ])
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(False)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        self.table.setColumnWidth(1, 145)
        self.table.setColumnWidth(2, 70)
        self.table.setColumnWidth(3, 165)

        main_layout.addWidget(self.table)

    def set_schema(self, schema: List[Dict[str, Any]]) -> None:
        """Строит таблицу и список тегов по переданной конфигурации параметров."""
        self._schema = schema
        self._schema_by_key = {item["key"]: item for item in schema}
        self._row_by_key.clear()
        self._editor_by_key.clear()
        self._strictness_by_key.clear()
        self._search_meta.clear()
        self._tags_by_row.clear()

        self.table.setRowCount(len(schema))
        all_tags = set()

        for row, item in enumerate(schema):
            key = item["key"]
            name = item["name"]
            unit = item.get("unit", "")
            tags = item.get("tags", [])
            aliases = item.get("aliases", [])

            self._row_by_key[key] = row
            self._tags_by_row.append(set(tags))
            all_tags.update(tags)

            meta = f"{name} {' '.join(aliases)} {key}".lower()
            self._search_meta.append(meta)

            name_item = QTableWidgetItem(name)
            name_item.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable)
            tooltip = f"Ключ БД: {key}"
            if aliases:
                tooltip += f"\nСинонимы: {', '.join(aliases)}"
            name_item.setToolTip(tooltip)
            self.table.setItem(row, 0, name_item)

            editor = self._create_editor(item)
            self._editor_by_key[key] = editor
            self.table.setCellWidget(row, 1, editor)

            unit_item = QTableWidgetItem(unit)
            unit_item.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable)
            unit_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(row, 2, unit_item)

            strict_editor = StrictnessEditor()
            strict_editor.strictnessChanged.connect(
                lambda _=None, k=key: self._on_strictness_changed(k)
            )
            self._strictness_by_key[key] = strict_editor
            self.table.setCellWidget(row, 3, strict_editor)

            tags_item = QTableWidgetItem(", ".join(tags))
            tags_item.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable)
            tags_item.setForeground(QColor("#666666"))
            self.table.setItem(row, 4, tags_item)

            self.table.setRowHeight(row, 30)
            self._update_row_style(row, editor.is_empty())

        self.tag_combo.blockSignals(True)
        self.tag_combo.clear()
        self.tag_combo.addItem("Все категории", userData=None)
        for tag in sorted(all_tags):
            self.tag_combo.addItem(tag, userData=tag)
        self.tag_combo.blockSignals(False)

        self._update_progress()
    def _create_editor(self, item: Dict[str, Any]) -> QWidget:
        key = item["key"]
        ptype = item.get("type", "str")

        if ptype == "float":
            editor = NullableDoubleSpinBox(
                decimals=item.get("decimals", 2),
                min_val=item.get("min", -1e9),
                max_val=item.get("max", 1e9),
            )
            editor.valueChanged.connect(lambda _=None, k=key: self._on_value_changed(k))
        elif ptype == "int":
            editor = NullableIntSpinBox(
                min_val=item.get("min", -1_000_000_000),
                max_val=item.get("max", 1_000_000_000),
            )
            editor.valueChanged.connect(lambda _=None, k=key: self._on_value_changed(k))
        elif ptype == "choice":
            editor = ChoiceCellEditor(choices=item.get("choices", []))
            editor.currentTextChanged.connect(lambda _=None, k=key: self._on_value_changed(k))
        elif ptype == "bool":
            editor = BoolCellEditor()
            editor.toggled.connect(lambda _=None, k=key: self._on_value_changed(k))
        else:
            editor = TextCellEditor()
            editor.textChanged.connect(lambda _=None, k=key: self._on_value_changed(k))

        editor.valueCommitted.connect(self._return_to_search)
        return editor

    def _on_value_changed(self, key: str):
        row = self._row_by_key[key]
        editor = self._editor_by_key[key]
        strict_editor = self._strictness_by_key[key]

        if editor.is_empty():
            strict_editor.set_strictness(None)
        elif strict_editor.get_strictness() is None:
            default_strict = self._schema_by_key[key].get("default_strictness", 1)
            strict_editor.set_strictness(default_strict)

        self._update_row_style(row, editor.is_empty())
        self._update_progress()
        self._emit_param_changed(key)

    def _on_strictness_changed(self, key: str):
        self._emit_param_changed(key)
        if self.strictness_filter.currentData() is not None:
            self._apply_filters()

    def _emit_param_changed(self, key: str):
        payload = {
            "value": self._editor_by_key[key].get_value(),
            "strictness": self._strictness_by_key[key].get_strictness(),
        }
        self.parameterChanged.emit(key, payload)

    def _update_row_style(self, row: int, is_empty: bool):
        bg = self.COLOR_EMPTY if is_empty else self.COLOR_FILLED
        for col in (0, 2, 4):
            cell = self.table.item(row, col)
            if cell:
                cell.setBackground(bg)

    def _update_progress(self):
        total = len(self._schema)
        filled = sum(1 for ed in self._editor_by_key.values() if not ed.is_empty())
        self.progress_label.setText(f"Заполнено: {filled} / {total}")

    def _apply_filters(self):
        query = self.search_input.text().strip().lower()
        selected_tag = self.tag_combo.currentData()
        selected_strictness = self.strictness_filter.currentData()
        only_empty = self.only_empty_cb.isChecked()

        for row in range(len(self._schema)):
            key = self._schema[row]["key"]

            if query:
                tokens = query.split()
                meta = self._search_meta[row]
                if not all(t in meta for t in tokens):
                    self.table.setRowHidden(row, True)
                    continue

            if selected_tag is not None:
                if selected_tag not in self._tags_by_row[row]:
                    self.table.setRowHidden(row, True)
                    continue

            if selected_strictness is not None:
                if self._strictness_by_key[key].get_strictness() != selected_strictness:
                    self.table.setRowHidden(row, True)
                    continue

            if only_empty:
                if not self._editor_by_key[key].is_empty():
                    self.table.setRowHidden(row, True)
                    continue

            self.table.setRowHidden(row, False)

    def _focus_first_visible_editor(self):
        for row in range(self.table.rowCount()):
            if not self.table.isRowHidden(row):
                self.table.selectRow(row)
                widget = self.table.cellWidget(row, 1)
                if isinstance(widget, BoolCellEditor):
                    widget.checkbox.setFocus()
                elif widget:
                    widget.setFocus()
                    if hasattr(widget, "selectAll"):
                        widget.selectAll()
                break

    def _return_to_search(self):
        self.search_input.setFocus()
        self.search_input.selectAll()

    def set_values(self, data: Dict[str, Any]) -> None:
        """Загружает значения вида {'key': {'value': 600.0, 'strictness': 1}}."""
        for key, editor in self._editor_by_key.items():
            strict_editor = self._strictness_by_key[key]
            raw = data.get(key)

            if isinstance(raw, dict):
                val = raw.get("value")
                strictness = raw.get("strictness")
            else:
                val = raw
                strictness = (
                    self._schema_by_key[key].get("default_strictness", 1)
                    if (val is not None and val != "" and val is not False)
                    else None
                )

            editor.set_value(val)
            strict_editor.set_strictness(strictness)
            row = self._row_by_key[key]
            self._update_row_style(row, editor.is_empty())

        self._update_progress()
        self._apply_filters()

    def get_values(self, include_empty: bool = True) -> Dict[str, Dict[str, Any]]:
        """Возвращает словарь вида {'key': {'value': 600.0, 'strictness': 1}}."""
        result: Dict[str, Dict[str, Any]] = {}
        for key, editor in self._editor_by_key.items():
            val = editor.get_value()
            strictness = self._strictness_by_key[key].get_strictness()
            is_empty = editor.is_empty()

            if include_empty or not is_empty:
                result[key] = {
                    "value": val,
                    "strictness": strictness,
                }
        return result
SAMPLE_CRANE_SCHEMA = [
    {
        "key": "crane_capacity_main",
        "name": "Грузоподъемность главного подъема",
        "aliases": ["г/п", "тоннаж", "груз"],
        "unit": "т",
        "type": "float",
        "decimals": 1,
        "default_strictness": 1,
        "tags": ["Общие параметры", "Механизм главного подъема"],
    },
    {
        "key": "crane_span",
        "name": "Пролет крана",
        "aliases": ["пролет", "l_кр"],
        "unit": "м",
        "type": "float",
        "decimals": 2,
        "default_strictness": 1,
        "tags": ["Общие параметры", "Геометрия крана и цеха"],
    },
    {
        "key": "lifting_height",
        "name": "Высота подъема",
        "aliases": ["высота", "h_под"],
        "unit": "м",
        "type": "float",
        "decimals": 2,
        "default_strictness": 1,
        "tags": ["Общие параметры", "Геометрия крана и цеха", "Механизм главного подъема"],
    },
    {
        "key": "work_regime_iso",
        "name": "Режим работы крана (ISO / ГОСТ)",
        "aliases": ["режим", "группа классификации", "а3", "а5", "а6"],
        "unit": "",
        "type": "choice",
        "choices": ["A3", "A4", "A5", "A6", "A7", "A8"],
        "default_strictness": 1,
        "tags": ["Общие параметры"],
    },
    {
        "key": "ambient_temp_min",
        "name": "Минимальная температура эксплуатации",
        "aliases": ["температура", "мороз", "у1", "ухл"],
        "unit": "°C",
        "type": "int",
        "default_strictness": 1,
        "tags": ["Общие параметры", "Геометрия крана и цеха"],
    },
    {
        "key": "trolley_drum_diameter",
        "name": "Диаметр барабана грузовой тележки",
        "aliases": ["барабан", "d_бар", "диам"],
        "unit": "мм",
        "type": "float",
        "decimals": 0,
        "default_strictness": 2,
        "tags": ["Механизмы тележки", "Механизм главного подъема"],
    },
    {
        "key": "trolley_wheel_diameter",
        "name": "Диаметр ходового колеса тележки",
        "aliases": ["колесо тележки", "d_кол", "диам"],
        "unit": "мм",
        "type": "float",
        "decimals": 0,
        "default_strictness": 2,
        "tags": ["Механизмы тележки", "Механизм передвижения тележки"],
    },
    {
        "key": "trolley_gauge",
        "name": "Колея грузовой тележки",
        "aliases": ["колея", "база тележки"],
        "unit": "мм",
        "type": "float",
        "decimals": 0,
        "default_strictness": 3,
        "tags": ["Механизмы тележки", "Геометрия крана и цеха"],
    },
    {
        "key": "trolley_hoist_motor_power",
        "name": "Мощность двигателя главного подъема (на тележке)",
        "aliases": ["мощность", "двиг подъема", "квт"],
        "unit": "кВт",
        "type": "float",
        "decimals": 1,
        "default_strictness": 2,
        "tags": ["Механизмы тележки", "Механизм главного подъема", "Все двигатели крана"],
    },
    {
        "key": "trolley_travel_motor_power",
        "name": "Мощность двигателя передвижения тележки",
        "aliases": ["мощность", "двиг тележки", "квт"],
        "unit": "кВт",
        "type": "float",
        "decimals": 2,
        "default_strictness": 3,
        "tags": ["Механизмы тележки", "Механизм передвижения тележки", "Все двигатели крана"],
    },
    {
        "key": "bridge_wheel_diameter",
        "name": "Диаметр ходового колеса моста",
        "aliases": ["колесо крана", "колесо моста", "диам"],
        "unit": "мм",
        "type": "float",
        "decimals": 0,
        "default_strictness": 2,
        "tags": ["Механизм передвижения крана"],
    },
    {
        "key": "bridge_travel_motor_power",
        "name": "Мощность двигателя передвижения крана (моста)",
        "aliases": ["мощность", "двиг моста", "квт"],
        "unit": "кВт",
        "type": "float",
        "decimals": 2,
        "default_strictness": 3,
        "tags": ["Механизм передвижения крана", "Все двигатели крана"],
    },
    {
        "key": "bridge_motor_count",
        "name": "Количество двигателей передвижения крана",
        "aliases": ["кол-во двигателей", "число приводов"],
        "unit": "шт",
        "type": "int",
        "default_strictness": 3,
        "tags": ["Механизм передвижения крана", "Все двигатели крана"],
    },
    {
        "key": "feeding_type",
        "name": "Тип питания",
        "aliases": ["частотник", "пч", "инвертор"],
        "unit": "",
        "type": "choice",
        "choices": ["Частотное", "релейно-контакторное", "Гибридное"],
        "default_strictness": 1,
        "tags": ["жопа"],
    },
    {
        "key": "rail_type",
        "name": "Тип подкранового рельса",
        "aliases": ["рельс", "кр70", "кр80", "кр100"],
        "unit": "",
        "type": "str",
        "default_strictness": 1,
        "tags": ["Геометрия крана и цеха", "Механизм передвижения крана"],
    },
]


class DemoWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Прототип: Ввод параметров крана из ТЗ (с жесткостью требований)")
        self.resize(980, 580)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        self.params_widget = ParametersTableWidget()
        self.params_widget.set_schema(SAMPLE_CRANE_SCHEMA)
        layout.addWidget(self.params_widget)

        btn_bar = QHBoxLayout()
        btn_load = QPushButton("Загрузить тестовые данные из БД")
        btn_save = QPushButton("Вывести get_values() в консоль")
        btn_clear = QPushButton("Очистить все")

        btn_load.clicked.connect(self._load_demo_data)
        btn_save.clicked.connect(self._print_values)
        btn_clear.clicked.connect(lambda: self.params_widget.set_values({}))

        btn_bar.addWidget(btn_load)
        btn_bar.addWidget(btn_save)
        btn_bar.addWidget(btn_clear)
        btn_bar.addStretch()
        layout.addLayout(btn_bar)

        self.params_widget.search_input.setFocus()

    def _load_demo_data(self):
        mock_db_data = {
            "crane_capacity_main": {"value": 32.0, "strictness": 1},
            "crane_span": {"value": 22.5, "strictness": 1},
            "work_regime_iso": {"value": "A5", "strictness": 1},
            "trolley_drum_diameter": {"value": 600, "strictness": 2},
            "trolley_gauge": {"value": 2500, "strictness": 3},
            "has_freq_converter": {"value": True, "strictness": 1},
            "rail_type": {"value": "КР80", "strictness": 1},
        }
        self.params_widget.set_values(mock_db_data)

    def _print_values(self):
        non_empty = self.params_widget.get_values(include_empty=False)
        print("\n--- Заполненные параметры (Вариант А) для сохранения в БД ---")
        for k, payload in non_empty.items():
            print(f"  {k}: {payload}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = DemoWindow()
    win.show()
    sys.exit(app.exec())
