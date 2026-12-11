"""Выбор цеха и редактирование его условий отдельно от формы крана."""

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QAbstractItemView,
    QDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
)

from .db_manager import DatabaseManager


class WorkshopEditorDialog(QDialog):
    """Единственное окно, где можно менять сохранённые параметры цеха."""

    def __init__(self, database: DatabaseManager, workshop: dict | None = None, parent=None):
        from ..widgets.shop_env_widget import ShopEnvWidget

        super().__init__(parent)
        self.database = database
        self.existing = workshop
        self.saved_workshop = None
        self.setWindowTitle("Изменить цех" if workshop else "Создать цех")
        self.resize(800, 600)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Название цеха:"))
        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("Например: Цех № 1")
        if workshop:
            self.name_edit.setText(workshop.get("name", ""))
        layout.addWidget(self.name_edit)

        self.shop_environment = ShopEnvWidget(self)
        if workshop:
            self.shop_environment.apply_data(workshop)
        layout.addWidget(self.shop_environment, 1)

        buttons = QHBoxLayout()
        buttons.addStretch(1)
        save_button = QPushButton("Сохранить цех")
        save_button.clicked.connect(self._save)
        buttons.addWidget(save_button)
        cancel_button = QPushButton("Отмена")
        cancel_button.clicked.connect(self.reject)
        buttons.addWidget(cancel_button)
        layout.addLayout(buttons)

    def _save(self):
        name = self.name_edit.text().strip()
        data = self.shop_environment.get_data()
        if not name:
            QMessageBox.warning(self, "Не указано название", "Введите название цеха.")
            self.name_edit.setFocus()
            return
        if data.get("span") is None or not data.get("crane_way_rail"):
            QMessageBox.warning(
                self,
                "Не заданы параметры пути",
                "Для цеха необходимо указать пролёт крана и рельс кранового пути.",
            )
            return
        try:
            workshop_id = self.database.save_workshop(
                name,
                data,
                workshop_id=self.existing["id"] if self.existing else None,
            )
            self.saved_workshop = self.database.get_workshop(workshop_id)
        except Exception as error:
            QMessageBox.critical(self, "Ошибка базы данных", f"Не удалось сохранить цех:\n{error}")
            return
        self.accept()


class WorkshopWindow(QDialog):
    """Список цехов для выбора, создания и отдельного редактирования."""

    workshop_selected = Signal(dict)

    COLUMNS = (
        ("id", "ID"),
        ("name", "Название цеха"),
        ("customer_ids", "Заказчики (ID)"),
        ("climate", "Климат"),
        ("crane_way_rail", "Рельс"),
        ("crane_way_length", "Длина пути, м"),
        ("span", "Пролёт, м"),
    )

    def __init__(
        self,
        database: DatabaseManager,
        current_workshop_id: int | None = None,
        parent=None,
    ):
        super().__init__(parent)
        self.database = database
        self.current_workshop_id = current_workshop_id
        self.setWindowTitle("Выбор цеха")
        self.resize(900, 520)

        layout = QVBoxLayout(self)
        search_row = QHBoxLayout()
        search_row.addWidget(QLabel("Поиск:"))
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("Название, климат или рельс")
        search_row.addWidget(self.search_edit, 1)
        layout.addLayout(search_row)

        self.table = QTableWidget(0, len(self.COLUMNS))
        self.table.setHorizontalHeaderLabels([title for _, title in self.COLUMNS])
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.doubleClicked.connect(self._select_current)
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)

        actions = QHBoxLayout()
        self.status_label = QLabel()
        actions.addWidget(self.status_label, 1)
        create_button = QPushButton("Создать цех")
        create_button.clicked.connect(self._create_workshop)
        actions.addWidget(create_button)
        self.edit_button = QPushButton("Изменить цех")
        self.edit_button.clicked.connect(self._edit_workshop)
        actions.addWidget(self.edit_button)
        self.select_button = QPushButton("Выбрать цех")
        self.select_button.clicked.connect(self._select_current)
        actions.addWidget(self.select_button)
        cancel_button = QPushButton("Отмена")
        cancel_button.clicked.connect(self.reject)
        actions.addWidget(cancel_button)
        layout.addLayout(actions)

        self.search_edit.textChanged.connect(self.refresh)
        self.refresh()

    def refresh(self, *_):
        records = self.database.search_workshops(self.search_edit.text())
        self.table.setRowCount(len(records))
        selected_row = -1
        for row_number, record in enumerate(records):
            for column, (key, _title) in enumerate(self.COLUMNS):
                value = record.get(key)
                if key == "customer_ids":
                    value = ", ".join(str(customer_id) for customer_id in value or [])
                item = QTableWidgetItem("" if value is None else str(value))
                if key == "id":
                    item.setData(Qt.ItemDataRole.UserRole, record["id"])
                self.table.setItem(row_number, column, item)
            if record["id"] == self.current_workshop_id:
                selected_row = row_number
        if selected_row >= 0:
            self.table.selectRow(selected_row)
        self.table.resizeColumnsToContents()
        self.status_label.setText(f"Цехов: {len(records)}. Двойной щелчок выбирает запись.")

    def _selected_id(self) -> int | None:
        row = self.table.currentRow()
        item = self.table.item(row, 0) if row >= 0 else None
        return int(item.text()) if item else None

    def _open_editor(self, workshop: dict | None = None):
        editor = WorkshopEditorDialog(self.database, workshop, self)
        if editor.exec() == QDialog.DialogCode.Accepted and editor.saved_workshop:
            saved = editor.saved_workshop
            self.current_workshop_id = saved["id"]
            self.refresh()
            self.workshop_selected.emit(saved)
            self.accept()

    def _create_workshop(self):
        self._open_editor()

    def _edit_workshop(self):
        workshop_id = self._selected_id()
        if workshop_id is None:
            QMessageBox.information(self, "Цех не выбран", "Выберите цех для изменения.")
            return
        workshop = self.database.get_workshop(workshop_id)
        if workshop:
            self._open_editor(workshop)

    def _select_current(self, *_):
        workshop_id = self._selected_id()
        if workshop_id is None:
            return
        workshop = self.database.get_workshop(workshop_id)
        if workshop:
            if workshop.get("span") is None or not workshop.get("crane_way_rail"):
                QMessageBox.warning(
                    self,
                    "В цехе не заданы параметры пути",
                    "Для выбора цеха укажите в его карточке пролёт и рельс кранового пути.",
                )
                return
            self.workshop_selected.emit(workshop)
            self.accept()
