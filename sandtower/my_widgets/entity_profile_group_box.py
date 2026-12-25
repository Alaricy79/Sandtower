import sqlite3
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QGroupBox, QMessageBox, QTreeView, QVBoxLayout, QWidget


class EntityProfileGroupBox(QGroupBox):
    """
    Универсальный виджет дерева связей сущности (Профиль).
    Поддерживает Promote в Qt Designer из QGroupBox.
    По двойному клику на дочерний элемент открывает карточку соответствующей сущности.
    """

    entity_activated = Signal(str, int)  # двойной клик по конкретной записи -> (target_type, target_id)
    link_requested = Signal(str)  # двойной клик по корневой ветке -> (target_type)

    # Общий реестр фабрик карточек: {"shop": callable(id), "customer": callable(id), ...}
    _card_openers: Dict[str, Callable[[int], Optional[QWidget]]] = {}

    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        if not self.title():
            self.setTitle("Профиль")

        self._entity_type: Optional[str] = None
        self._entity_id: Optional[int] = None
        self._loader_fn: Optional[Callable[[int], List[Tuple[str, str, List[Dict[str, Any]]]]]] = None
        self._open_windows: List[QWidget] = []

        self._init_ui()
        self._register_default_openers()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 12, 8, 8)

        self.tree_view = QTreeView(self)
        self.tree_view.setEditTriggers(QTreeView.EditTrigger.NoEditTriggers)
        self.tree_view.setHeaderHidden(True)
        self.tree_view.doubleClicked.connect(self._on_double_clicked)

        self._model = QStandardItemModel(self)
        self.tree_view.setModel(self._model)

        layout.addWidget(self.tree_view)

    @classmethod
    def register_card_opener(cls, entity_type: str, opener: Callable[[int], Optional[QWidget]]):
        """Регистрирует функцию открытия карточки для заданного типа сущности."""
        cls._card_openers[entity_type] = opener

    def _register_default_openers(self):
        """Ленивая регистрация карточек без привязки к конкретному экземпляру профиля."""
        if "shop" not in self._card_openers:
            def open_shop(shop_id: int):
                from widgets.shop_card_widget import ShopCardWidget
                w = ShopCardWidget(shop_id=shop_id)
                w.show()
                return w
            self.register_card_opener("shop", open_shop)

        if "customer" not in self._card_openers:
            def open_customer(customer_id: int):
                from widgets.customer_card_widget import CustomerCardWidget
                w = CustomerCardWidget(customer_id=customer_id)
                w.show()
                return w
            self.register_card_opener("customer", open_customer)

        if "tender" not in self._card_openers:
            def open_tender(tender_id: int):
                from widgets.tender_card_widget import TenderCardWidget
                w = TenderCardWidget(tender_id=tender_id)
                w.show()
                return w
            self.register_card_opener("tender", open_tender)

    # ================= ПРИВЯЗКА И ОБНОВЛЕНИЕ =================

    def bind_profile(
        self,
        entity_type: str,
        entity_id: int,
        loader_fn: Callable[[int], List[Tuple[str, str, List[Dict[str, Any]]]]],
    ):
        """
        Привязывает дерево к конкретной записи и задаёт функцию загрузки веток.
        :param entity_type: тип текущей карточки ('shop', 'customer', 'tender', 'crane')
        :param entity_id: ID текущей записи
        :param loader_fn: функция(entity_id), возвращающая список веток:
                          [(target_type, "Заголовок ветки", [{"id": 1, "title": "..."}, ...]), ...]
        """
        self._entity_type = entity_type
        self._entity_id = entity_id
        self._loader_fn = loader_fn
        self.refresh()

    def refresh(self):
        """Перечитывает связи из БД и перестраивает дерево."""
        self._model.removeRows(0, self._model.rowCount())
        if self._entity_id is None or self._loader_fn is None:
            return

        branches = self._loader_fn(self._entity_id)

        for target_type, branch_title, items in branches:
            root_item = QStandardItem(f"{branch_title} ({len(items)})")
            font = root_item.font()
            font.setBold(True)
            root_item.setFont(font)
            # Сохраняем тип ветки для открытия диспетчера связей по двойному клику на заголовок
            root_item.setData(target_type, Qt.ItemDataRole.UserRole)
            root_item.setData(True, Qt.ItemDataRole.UserRole + 1)
            root_item.setToolTip("Двойной клик — добавить или привязать запись")

            if items:
                for entry in items:
                    rec_id = entry.get("id")
                    title = str(entry.get("title") or f"#{rec_id}")
                    child = QStandardItem(title)
                    child.setData((target_type, rec_id), Qt.ItemDataRole.UserRole)
                    child.setToolTip("Двойной клик — открыть карточку")
                    root_item.appendRow(child)
            else:
                empty_item = QStandardItem("— нет записей —")
                empty_item.setForeground(Qt.GlobalColor.gray)
                root_item.appendRow(empty_item)

            self._model.appendRow(root_item)

        self.tree_view.expandAll()

    def _on_double_clicked(self, index):
        if not index.isValid():
            return
        item = self._model.itemFromIndex(index)
        if item is None:
            return

        # 1. Если кликнули по корневому заголовку ветки ("Заказчики", "Цеха" и т.д.)
        if item.data(Qt.ItemDataRole.UserRole + 1) is True:
            branch_type = item.data(Qt.ItemDataRole.UserRole)
            if branch_type:
                self.link_requested.emit(str(branch_type))
            return

        # 2. Если кликнули по конкретному дочернему элементу
        payload = item.data(Qt.ItemDataRole.UserRole)
        if not payload or not isinstance(payload, tuple):
            return

        target_type, target_id = payload
        if target_id is None:
            return

        self.entity_activated.emit(target_type, int(target_id))

        opener = self._card_openers.get(target_type)
        if opener is not None:
            win = opener(int(target_id))
            if win is not None:
                for sig_name in (
                    "shop_saved", "shop_deleted",
                    "customer_saved", "customer_deleted",
                    "tender_saved", "tender_deleted",
                    "crane_saved", "crane_deleted",
                ):
                    sig = getattr(win, sig_name, None)
                    if sig is not None:
                        sig.connect(lambda *_: self.refresh())
                self._open_windows.append(win)
        else:
            QMessageBox.information(
                self,
                "Карточка в разработке",
                f"Карточка для сущности «{target_type}» (ID: {target_id:06d}) ещё не реализована.",
            )

