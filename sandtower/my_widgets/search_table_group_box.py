from typing import Any, Dict, List, Optional, Sequence
from PySide6.QtCore import QSortFilterProxyModel, Qt, Signal
from PySide6.QtGui import QStandardItem, QStandardItemModel
from PySide6.QtWidgets import (
    QAbstractItemView,
    QApplication,
    QGroupBox,
    QHeaderView,
    QLineEdit,
    QTableView,
    QVBoxLayout,
    QWidget,
    QDialog,
    QHBoxLayout,
    QPushButton
)


class MultiColumnFilterProxy(QSortFilterProxyModel):
    """Прокси-модель для поиска подстроки сразу по всем колонкам таблицы."""

    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.setFilterCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        self.setSortRole(Qt.ItemDataRole.EditRole)
        self._search_text: str = ""

    def set_search_text(self, text: str):
        self._search_text = text.strip().lower()
        self.invalidateFilter()

    def filterAcceptsRow(self, source_row: int, source_parent) -> bool:
        if not self._search_text:
            return True

        model = self.sourceModel()
        if model is None:
            return True

        for col in range(model.columnCount(source_parent)):
            idx = model.index(source_row, col, source_parent)
            cell_text = str(model.data(idx, Qt.ItemDataRole.DisplayRole) or "").lower()
            if self._search_text in cell_text:
                return True
        return False


class SearchTableGroupBox(QGroupBox):
    """
    Универсальный виджет поиска и выбора записи из таблицы.
    Поддерживает Promote в Qt Designer из QGroupBox.
    """

    row_chosen = Signal(int)          # двойной клик или Enter по строке -> передаёт ID записи
    selection_changed = Signal(object)  # смена выделения -> передаёт ID записи (int) или None

    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        if not self.title():
            self.setTitle("Поиск и выбор сущности")

        self._id_key: str = "id"
        self._column_keys: List[str] = []

        self._init_ui()
        self._connect_signals()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 12, 8, 8)
        layout.setSpacing(6)

        self.le_search = QLineEdit(self)
        self.le_search.setPlaceholderText("Поиск по таблице...")
        self.le_search.setClearButtonEnabled(True)

        self.tv_data_table = QTableView(self)
        self.tv_data_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tv_data_table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tv_data_table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tv_data_table.setAlternatingRowColors(True)
        self.tv_data_table.setSortingEnabled(True)
        self.tv_data_table.verticalHeader().setVisible(False)
        self.tv_data_table.horizontalHeader().setStretchLastSection(True)
        self.tv_data_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Interactive)

        self._source_model = QStandardItemModel(self)
        self._proxy_model = MultiColumnFilterProxy(self)
        self._proxy_model.setSourceModel(self._source_model)
        self.tv_data_table.setModel(self._proxy_model)

        layout.addWidget(self.le_search)
        layout.addWidget(self.tv_data_table)

    def _connect_signals(self):
        self.le_search.textChanged.connect(self._proxy_model.set_search_text)
        self.tv_data_table.doubleClicked.connect(self._on_double_clicked)
        self.tv_data_table.selectionModel().selectionChanged.connect(self._on_selection_changed)

    # ================= ПУБЛИЧНОЕ API =================

    def set_data(
        self,
        columns: Sequence[tuple[str, str]],
        rows: Sequence[Dict[str, Any]],
        id_key: str = "id",
    ):
        """
        Заполняет таблицу данными.
        :param columns: список пар (ключ_в_словаре, Заголовок_колонки), например:
                        [("id", "ID"), ("name", "Наименование"), ("span", "Пролёт, м")]
        :param rows: список словарей с данными из БД
        :param id_key: ключ словаря, в котором хранится первичный ключ (ID) записи
        """
        self._id_key = id_key
        self._column_keys = [col_key for col_key, _ in columns]

        self._source_model.clear()
        self._source_model.setHorizontalHeaderLabels([title for _, title in columns])

        for row_dict in rows:
            record_id = row_dict.get(id_key)
            items: List[QStandardItem] = []

            for col_idx, (col_key, _) in enumerate(columns):
                raw_val = row_dict.get(col_key, "")
                if col_key == id_key and isinstance(raw_val, int):
                    display_text = f"{raw_val:06d}"
                elif raw_val is None:
                    display_text = ""
                else:
                    display_text = str(raw_val)

                item = QStandardItem(display_text)
                # В EditRole кладём исходное значение (число или строку) для правильной сортировки
                item.setData(raw_val if raw_val is not None else "", Qt.ItemDataRole.EditRole)
                # В первую ячейку строки сохраняем ID и весь словарь записи
                if col_idx == 0:
                    item.setData(record_id, Qt.ItemDataRole.UserRole)
                    item.setData(dict(row_dict), Qt.ItemDataRole.UserRole + 1)

                items.append(item)

            self._source_model.appendRow(items)

        self.tv_data_table.resizeColumnsToContents()
        self.selection_changed.emit(None)

    def get_selected_id(self) -> Optional[int]:
        """Возвращает ID выделенной строки или None."""
        indexes = self.tv_data_table.selectionModel().selectedRows()
        if not indexes:
            return None
        source_idx = self._proxy_model.mapToSource(indexes[0])
        item = self._source_model.item(source_idx.row(), 0)
        return item.data(Qt.ItemDataRole.UserRole) if item else None

    def get_selected_row(self) -> Optional[Dict[str, Any]]:
        """Возвращает полный словарь данных выделенной строки или None."""
        indexes = self.tv_data_table.selectionModel().selectedRows()
        if not indexes:
            return None
        source_idx = self._proxy_model.mapToSource(indexes[0])
        item = self._source_model.item(source_idx.row(), 0)
        return item.data(Qt.ItemDataRole.UserRole + 1) if item else None

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            selected_id = self.get_selected_id()
            if selected_id is not None:
                self.row_chosen.emit(selected_id)
                return
        super().keyPressEvent(event)

    def _on_double_clicked(self, proxy_index):
        if not proxy_index.isValid():
            return
        source_idx = self._proxy_model.mapToSource(proxy_index)
        item = self._source_model.item(source_idx.row(), 0)
        if item is not None:
            record_id = item.data(Qt.ItemDataRole.UserRole)
            if record_id is not None:
                self.row_chosen.emit(record_id)

    def _on_selection_changed(self, selected, deselected):
        self.selection_changed.emit(self.get_selected_id())

    @classmethod
    def choose(
        cls,
        parent: Optional[QWidget],
        title: str,
        columns: Sequence[tuple[str, str]],
        rows: Sequence[Dict[str, Any]],
        id_key: str = "id",
    ) -> Optional[int]:
        """Открывает модальное окно выбора и возвращает ID выбранной строки по двойному клику или кнопке."""

        dlg = QDialog(parent)
        dlg.setWindowTitle(title)
        dlg.resize(700, 460)

        vbox = QVBoxLayout(dlg)
        selector = cls(dlg)
        selector.setTitle(title)
        selector.set_data(columns=columns, rows=rows, id_key=id_key)

        btn_box = QHBoxLayout()
        btn_choose = QPushButton("Выбрать", dlg)
        btn_choose.setEnabled(False)
        btn_cancel = QPushButton("Отмена", dlg)
        btn_box.addStretch(1)
        btn_box.addWidget(btn_choose)
        btn_box.addWidget(btn_cancel)

        vbox.addWidget(selector)
        vbox.addLayout(btn_box)

        chosen_id: Optional[int] = None

        def accept_id(rid: Optional[int]):
            nonlocal chosen_id
            if rid is not None:
                chosen_id = rid
                dlg.accept()

        selector.selection_changed.connect(lambda rid: btn_choose.setEnabled(rid is not None))
        selector.row_chosen.connect(accept_id)
        btn_choose.clicked.connect(lambda: accept_id(selector.get_selected_id()))
        btn_cancel.clicked.connect(dlg.reject)

        dlg.exec()
        return chosen_id



if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)
    w = SearchTableGroupBox()
    w.resize(620, 420)
    w.set_data(
        columns=[
            ("id", "ID"),
            ("kind", "Тип"),
            ("name", "Наименование"),
            ("span", "Пролёт, м"),
            ("rail_type", "Рельс"),
        ],
        rows=[
            {"id": 1, "kind": "Цех", "name": "Литейный цех №1", "span": 22.5, "rail_type": "КР 100"},
            {"id": 2, "kind": "Площадка", "name": "Открытый склад металла", "span": 32.0, "rail_type": "КР 80"},
            {"id": 3, "kind": "Цех", "name": "Механосборочный пролёт А", "span": 18.0, "rail_type": "Р-43"},
        ],
    )
    w.row_chosen.connect(lambda rid: print("Выбрана запись ID:", rid))
    w.show()
    sys.exit(app.exec())
