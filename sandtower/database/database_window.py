"""Окно поиска и открытия сохранённых кранов."""

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
)

from .db_manager import BASE_FIELDS, DETAIL_FIELDS, DatabaseManager


class DatabaseWindow(QDialog):
    crane_selected = Signal(int)

    COLUMNS = (
        ("id", "ID"),
        ("name", "Название"),
        ("customer_name", "Заказчик"),
        ("workshop_name", "Цех"),
        ("tender_name", "Тендер"),
        ("cap", "Г/п, т"),
        ("aux_cap", "Всп. г/п, т"),
        ("span", "Пролёт, м"),
        ("mod", "Режим"),
        ("height", "Высота подъёма, м"),
    )

    def __init__(self, database: DatabaseManager, parent=None):
        super().__init__(parent)
        self.database = database
        self.setWindowTitle("База кранов")
        self.resize(1000, 600)

        layout = QVBoxLayout(self)
        filters = QHBoxLayout()
        filters.addWidget(QLabel("Поле:"))
        self.field_combo = QComboBox()
        self.field_combo.addItem("Все поля", None)
        self.field_combo.addItem("Название", "name")
        self.field_combo.addItem("Заказчик", "customer_name")
        self.field_combo.addItem("Цех", "workshop_name")
        self.field_combo.addItem("Тендер", "tender_name")
        for field in (*BASE_FIELDS, *DETAIL_FIELDS):
            self.field_combo.addItem(field, field)
        filters.addWidget(self.field_combo)
        filters.addWidget(QLabel("Поиск:"))
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("Введите значение для поиска")
        filters.addWidget(self.search_edit, 1)
        layout.addLayout(filters)

        self.table = QTableWidget(0, len(self.COLUMNS))
        self.table.setHorizontalHeaderLabels([title for _, title in self.COLUMNS])
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSortingEnabled(True)
        self.table.doubleClicked.connect(self._open_selected)
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)

        self.status_label = QLabel()
        layout.addWidget(self.status_label)

        self.search_edit.textChanged.connect(self.refresh)
        self.field_combo.currentIndexChanged.connect(self.refresh)
        self.refresh()

    def refresh(self, *_):
        records = self.database.search_cranes(
            self.field_combo.currentData(), self.search_edit.text()
        )
        self.table.setSortingEnabled(False)
        self.table.setRowCount(len(records))
        for row_number, record in enumerate(records):
            for column, (key, _title) in enumerate(self.COLUMNS):
                value = record.get(key)
                if key == "mod" and value is not None:
                    value = f"A{value}"
                item = QTableWidgetItem("" if value is None else str(value))
                if key == "id":
                    item.setData(Qt.ItemDataRole.UserRole, record["id"])
                self.table.setItem(row_number, column, item)
        self.table.setSortingEnabled(True)
        self.table.resizeColumnsToContents()
        self.status_label.setText(f"Найдено записей: {len(records)}. Двойной щелчок открывает кран.")

    def _open_selected(self, index):
        item = self.table.item(index.row(), 0)
        if item is None:
            return
        self.crane_selected.emit(int(item.text()))
        self.accept()
