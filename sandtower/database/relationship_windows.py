"""Окна управления заказчиками и тендерами."""

from PySide6.QtCore import QDate, Qt, Signal
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QDateEdit,
    QDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
)

from .db_manager import DatabaseManager


class CustomerEditorDialog(QDialog):
    def __init__(self, database: DatabaseManager, customer: dict | None = None, parent=None):
        super().__init__(parent)
        self.database = database
        self.existing = customer
        self.saved_customer = None
        self.setWindowTitle("Изменить заказчика" if customer else "Создать заказчика")
        self.resize(620, 560)

        layout = QVBoxLayout(self)
        form = QFormLayout()
        self.property_combo = QComboBox()
        self.property_combo.addItems(["ООО", "—", "ФЛ", "ИП", "АО", "ОАО", "ЗАО"])
        if customer and customer.get("property_form"):
            index = self.property_combo.findText(customer["property_form"])
            if index >= 0:
                self.property_combo.setCurrentIndex(index)
        self.name_edit = QLineEdit(customer.get("name", "") if customer else "")
        self.date_edit = QDateEdit()
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDate(QDate.currentDate())
        if customer and customer.get("request_date"):
            date = QDate.fromString(customer["request_date"], Qt.DateFormat.ISODate)
            if date.isValid():
                self.date_edit.setDate(date)
        self.notes_edit = QTextEdit(customer.get("notes", "") if customer else "")
        form.addRow("Форма собственности:", self.property_combo)
        form.addRow("Наименование:", self.name_edit)
        form.addRow("Дата обращения:", self.date_edit)
        form.addRow("Контакты и примечания:", self.notes_edit)
        layout.addLayout(form)

        layout.addWidget(QLabel("Цехи заказчика (можно выбрать несколько):"))
        self.workshop_list = QListWidget()
        selected = set(customer.get("workshop_ids", [])) if customer else set()
        for workshop in database.search_workshops():
            item = QListWidgetItem(f"{workshop['name']} — {workshop.get('span') or 'без пролёта'} м")
            item.setData(Qt.ItemDataRole.UserRole, workshop["id"])
            item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            item.setCheckState(
                Qt.CheckState.Checked if workshop["id"] in selected else Qt.CheckState.Unchecked
            )
            self.workshop_list.addItem(item)
        layout.addWidget(self.workshop_list, 1)

        buttons = QHBoxLayout()
        buttons.addStretch(1)
        save_button = QPushButton("Сохранить заказчика")
        save_button.clicked.connect(self._save)
        buttons.addWidget(save_button)
        cancel_button = QPushButton("Отмена")
        cancel_button.clicked.connect(self.reject)
        buttons.addWidget(cancel_button)
        layout.addLayout(buttons)

    def _save(self):
        name = self.name_edit.text().strip()
        if not name:
            QMessageBox.warning(self, "Не указано наименование", "Введите наименование заказчика.")
            self.name_edit.setFocus()
            return
        workshop_ids = [
            self.workshop_list.item(index).data(Qt.ItemDataRole.UserRole)
            for index in range(self.workshop_list.count())
            if self.workshop_list.item(index).checkState() == Qt.CheckState.Checked
        ]
        try:
            customer_id = self.database.save_customer(
                name=name,
                property_form=self.property_combo.currentText(),
                request_date=self.date_edit.date().toString(Qt.DateFormat.ISODate),
                notes=self.notes_edit.toPlainText().strip(),
                customer_id=self.existing["id"] if self.existing else None,
                workshop_ids=workshop_ids,
            )
            self.saved_customer = self.database.get_customer(customer_id)
        except Exception as error:
            QMessageBox.critical(
                self,
                "Не удалось сохранить заказчика",
                f"Проверьте связи заказчика с цехами и тендерами:\n{error}",
            )
            return
        self.accept()


class CustomerWindow(QDialog):
    customer_selected = Signal(dict)
    COLUMNS = (("id", "ID"), ("name", "Заказчик"), ("property_form", "Форма"))

    def __init__(self, database: DatabaseManager, parent=None, management_only: bool = False):
        super().__init__(parent)
        self.database = database
        self.management_only = management_only
        self.setWindowTitle("Заказчики")
        self.resize(760, 480)
        layout = QVBoxLayout(self)
        search_row = QHBoxLayout()
        search_row.addWidget(QLabel("Поиск:"))
        self.search_edit = QLineEdit()
        search_row.addWidget(self.search_edit, 1)
        layout.addLayout(search_row)
        self.table = QTableWidget(0, len(self.COLUMNS))
        self.table.setHorizontalHeaderLabels([title for _, title in self.COLUMNS])
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.doubleClicked.connect(self._customer_activated)
        layout.addWidget(self.table)
        actions = QHBoxLayout()
        self.status = QLabel()
        actions.addWidget(self.status, 1)
        button_actions = [("Создать заказчика", self._create), ("Изменить", self._edit)]
        if not management_only:
            button_actions.append(("Выбрать", self._select_current))
        for label, callback in button_actions:
            button = QPushButton(label)
            button.clicked.connect(callback)
            actions.addWidget(button)
        cancel = QPushButton("Закрыть")
        cancel.clicked.connect(self.reject)
        actions.addWidget(cancel)
        layout.addLayout(actions)
        self.search_edit.textChanged.connect(self.refresh)
        self.refresh()

    def refresh(self, *_):
        records = self.database.search_customers(self.search_edit.text())
        self.table.setRowCount(len(records))
        for row, record in enumerate(records):
            for column, (key, _title) in enumerate(self.COLUMNS):
                self.table.setItem(row, column, QTableWidgetItem(str(record.get(key) or "")))
        self.table.resizeColumnsToContents()
        self.status.setText(f"Заказчиков: {len(records)}")

    def _selected_customer(self):
        row = self.table.currentRow()
        if row < 0 or self.table.item(row, 0) is None:
            return None
        return self.database.get_customer(int(self.table.item(row, 0).text()))

    def _open_editor(self, customer=None):
        editor = CustomerEditorDialog(self.database, customer, self)
        if editor.exec() == QDialog.DialogCode.Accepted and editor.saved_customer:
            self.refresh()
            if not self.management_only:
                self.customer_selected.emit(editor.saved_customer)
                self.accept()

    def _create(self):
        self._open_editor()

    def _edit(self):
        customer = self._selected_customer()
        if customer:
            self._open_editor(customer)

    def _select_current(self, *_):
        customer = self._selected_customer()
        if customer:
            self.customer_selected.emit(customer)
            self.accept()

    def _customer_activated(self, *_):
        if self.management_only:
            self._edit()
        else:
            self._select_current()


class TenderEditorDialog(QDialog):
    def __init__(
        self,
        database: DatabaseManager,
        tender: dict | None = None,
        parent=None,
        initial_customer_id: int | None = None,
        initial_workshop_ids: list[int] | None = None,
    ):
        super().__init__(parent)
        self.database = database
        self.existing = tender
        self.saved_tender = None
        self.setWindowTitle("Изменить тендер" if tender else "Создать тендер")
        self.resize(520, 200)
        layout = QVBoxLayout(self)
        form = QFormLayout()
        self.name_edit = QLineEdit(tender.get("name", "") if tender else "")
        self.customer_combo = QComboBox()
        self.customer_combo.addItem("— выберите заказчика —", None)
        for customer in database.search_customers():
            self.customer_combo.addItem(customer["name"], customer["id"])
        self.workshop_list = QListWidget()
        self.workshop_list.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.customer_combo.currentIndexChanged.connect(self._load_customer_workshops)
        form.addRow("Название тендера:", self.name_edit)
        form.addRow("Заказчик:", self.customer_combo)
        layout.addLayout(form)
        layout.addWidget(QLabel("Цехи тендера (можно выбрать несколько):"))
        layout.addWidget(self.workshop_list, 1)

        if tender or initial_customer_id is not None:
            customer_id = tender["customer_id"] if tender else initial_customer_id
            index = self.customer_combo.findData(customer_id)
            if index >= 0:
                self.customer_combo.setCurrentIndex(index)
        self._load_customer_workshops()
        selected_workshops = set(
            tender.get("workshop_ids", []) if tender else (initial_workshop_ids or [])
        )
        for index in range(self.workshop_list.count()):
            item = self.workshop_list.item(index)
            if item.data(Qt.ItemDataRole.UserRole) in selected_workshops:
                item.setCheckState(Qt.CheckState.Checked)

        buttons = QHBoxLayout()
        buttons.addStretch(1)
        save = QPushButton("Сохранить тендер")
        save.clicked.connect(self._save)
        buttons.addWidget(save)
        cancel = QPushButton("Отмена")
        cancel.clicked.connect(self.reject)
        buttons.addWidget(cancel)
        layout.addLayout(buttons)

    def _load_customer_workshops(self, *_):
        previously_selected = {
            self.workshop_list.item(index).data(Qt.ItemDataRole.UserRole)
            for index in range(self.workshop_list.count())
            if self.workshop_list.item(index).checkState() == Qt.CheckState.Checked
        }
        customer_id = self.customer_combo.currentData()
        self.workshop_list.clear()
        if customer_id is None:
            return
        customer = self.database.get_customer(int(customer_id))
        if not customer:
            return
        for workshop_id in customer["workshop_ids"]:
            workshop = self.database.get_workshop(workshop_id)
            if workshop:
                item = QListWidgetItem(workshop["name"])
                item.setData(Qt.ItemDataRole.UserRole, workshop_id)
                item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
                item.setCheckState(
                    Qt.CheckState.Checked
                    if workshop_id in previously_selected
                    else Qt.CheckState.Unchecked
                )
                self.workshop_list.addItem(item)

    def _save(self):
        name = self.name_edit.text().strip()
        customer_id = self.customer_combo.currentData()
        workshop_ids = [
            self.workshop_list.item(index).data(Qt.ItemDataRole.UserRole)
            for index in range(self.workshop_list.count())
            if self.workshop_list.item(index).checkState() == Qt.CheckState.Checked
        ]
        if not name or customer_id is None or not workshop_ids:
            QMessageBox.warning(
                self,
                "Заполните тендер",
                "Укажите название, заказчика и выберите хотя бы один связанный с ним цех.",
            )
            return
        try:
            tender_id = self.database.save_tender(
                name,
                int(customer_id),
                workshop_ids,
                tender_id=self.existing["id"] if self.existing else None,
            )
            self.saved_tender = self.database.get_tender(tender_id)
        except Exception as error:
            QMessageBox.critical(self, "Ошибка базы данных", f"Не удалось сохранить тендер:\n{error}")
            return
        self.accept()


class TenderWindow(QDialog):
    tender_selected = Signal(dict)
    COLUMNS = (
        ("id", "ID"),
        ("name", "Тендер"),
        ("customer_name", "Заказчик"),
        ("workshop_name", "Цех"),
    )

    def __init__(
        self,
        database: DatabaseManager,
        parent=None,
        default_customer_id: int | None = None,
        default_workshop_ids: list[int] | None = None,
    ):
        super().__init__(parent)
        self.database = database
        self.default_customer_id = default_customer_id
        self.default_workshop_ids = default_workshop_ids or []
        self.setWindowTitle("Тендеры")
        self.resize(900, 480)
        layout = QVBoxLayout(self)
        search_row = QHBoxLayout()
        search_row.addWidget(QLabel("Поиск:"))
        self.search_edit = QLineEdit()
        search_row.addWidget(self.search_edit, 1)
        layout.addLayout(search_row)
        self.table = QTableWidget(0, len(self.COLUMNS))
        self.table.setHorizontalHeaderLabels([title for _, title in self.COLUMNS])
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.doubleClicked.connect(self._select_current)
        layout.addWidget(self.table)
        actions = QHBoxLayout()
        self.status = QLabel()
        actions.addWidget(self.status, 1)
        for label, callback in (
            ("Создать тендер", self._create),
            ("Изменить", self._edit),
            ("Добавить кран в тендер", self._select_current),
        ):
            button = QPushButton(label)
            button.clicked.connect(callback)
            actions.addWidget(button)
        cancel = QPushButton("Закрыть")
        cancel.clicked.connect(self.reject)
        actions.addWidget(cancel)
        layout.addLayout(actions)
        self.search_edit.textChanged.connect(self.refresh)
        self.refresh()

    def refresh(self, *_):
        records = self.database.search_tenders(self.search_edit.text())
        self.table.setRowCount(len(records))
        for row, record in enumerate(records):
            for column, (key, _title) in enumerate(self.COLUMNS):
                self.table.setItem(row, column, QTableWidgetItem(str(record.get(key) or "")))
        self.table.resizeColumnsToContents()
        self.status.setText(f"Тендеров: {len(records)}")

    def _selected_tender(self):
        row = self.table.currentRow()
        if row < 0 or self.table.item(row, 0) is None:
            return None
        return self.database.get_tender(int(self.table.item(row, 0).text()))

    def _open_editor(self, tender=None):
        editor = TenderEditorDialog(
            self.database,
            tender,
            self,
            initial_customer_id=self.default_customer_id,
            initial_workshop_ids=self.default_workshop_ids,
        )
        if editor.exec() == QDialog.DialogCode.Accepted and editor.saved_tender:
            self.refresh()
            self.tender_selected.emit(editor.saved_tender)
            self.accept()

    def _create(self):
        self._open_editor()

    def _edit(self):
        tender = self._selected_tender()
        if tender:
            self._open_editor(tender)

    def _select_current(self, *_):
        tender = self._selected_tender()
        if tender:
            self.tender_selected.emit(tender)
            self.accept()
