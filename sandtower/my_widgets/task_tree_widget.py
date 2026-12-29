from PySide6.QtWidgets import QTreeWidget, QTreeWidgetItem, QMenu
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QAction

class TaskTreeWidget(QTreeWidget):
    # Сигнал, который можно слушать в главной форме при изменении дерева
    tasks_changed = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        
        # Базовая настройка колонок
        self.setColumnCount(2)
        self.setHeaderLabels(["Задача / Подзадача", "Статус"])
        self.setColumnWidth(0, 280)

        # Настраиваемый список шаблонов подзадач (можно менять извне)
        self.subtask_templates = [
            "Разработка КД",
            "Расчет на прочность",
            "Согласование ТЗ",
            "Закупка комплектующих",
            "Сборка и испытания"
        ]

        # Включаем кастомное контекстное меню по правой кнопке мыши
        self.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.customContextMenuRequested.connect(self._show_context_menu)

    def set_subtask_templates(self, templates: list[str]):
        """Метод для передачи своего списка шаблонов из кода формы или БД."""
        self.subtask_templates = templates

    def add_root_task(self, title: str = "Новая задача") -> QTreeWidgetItem:
        """Создает корневую задачу (привязывается к кнопке 'Создать задачу')."""
        item = self._create_task_item(title)
        self.addTopLevelItem(item)
        item.setExpanded(True)
        self.tasks_changed.emit()
        return item

    def add_subtask(self, parent_item: QTreeWidgetItem, title: str) -> QTreeWidgetItem:
        """Добавляет дочернюю задачу к выбранному узлу."""
        sub_item = self._create_task_item(title)
        parent_item.addChild(sub_item)
        parent_item.setExpanded(True)
        self.tasks_changed.emit()
        return sub_item

    def _create_task_item(self, title: str) -> QTreeWidgetItem:
        """Вспомогательный метод создания узла с чекбоксом и редактированием."""
        item = QTreeWidgetItem([title, "В работе"])
        item.setFlags(
            item.flags()
            | Qt.ItemFlag.ItemIsUserCheckable
            | Qt.ItemFlag.ItemIsEditable
        )
        item.setCheckState(0, Qt.CheckState.Unchecked)
        return item

    def _show_context_menu(self, position):
        """Формирование меню при клике ПКМ."""
        item = self.itemAt(position)
        menu = QMenu(self)

        # Если кликнули по существующей задаче
        if item is not None:
            sub_menu = menu.addMenu("Добавить подзадачу из списка")
            
            for template_name in self.subtask_templates:
                action = QAction(template_name, self)
                # Используем lambda с фиксацией аргументов (checked=False, name=...)
                action.triggered.connect(
                    lambda checked=False, name=template_name: self.add_subtask(item, name)
                )
                sub_menu.addAction(action)

            menu.addSeparator()
            
            custom_action = QAction("Добавить произвольную подзадачу...", self)
            custom_action.triggered.connect(
                lambda: self.add_subtask(item, "Новая подзадача")
            )
            menu.addAction(custom_action)

            delete_action = QAction("Удалить узел", self)
            delete_action.triggered.connect(lambda: self._delete_item(item))
            menu.addAction(delete_action)

        # Если кликнули по пустому месту в виджете
        else:
            add_root_action = QAction("Создать корневую задачу", self)
            add_root_action.triggered.connect(lambda: self.add_root_task("Новая задача"))
            menu.addAction(add_root_action)

        # Показываем меню в глобальных координатах курсора
        menu.exec(self.viewport().mapToGlobal(position))

    def _delete_item(self, item: QTreeWidgetItem):
        """Удаление узла (корневого или вложенного)."""
        parent = item.parent()
        if parent:
            parent.removeChild(item)
        else:
            index = self.indexOfTopLevelItem(item)
            self.takeTopLevelItem(index)
        self.tasks_changed.emit()
