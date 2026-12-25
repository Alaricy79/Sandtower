import sys
from pathlib import Path
from typing import Optional

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QApplication, QMessageBox, QWidget

from database.shops_repo import ShopsRepository
from forms.ui_information_connections_form import Ui_f_information_connections
from my_widgets.search_table_group_box import SearchTableGroupBox
from widgets.shop_card_widget import ShopCardWidget


class InformationConnectionsWidget(QWidget):
    """Диспетчер выбора и создания связанных сущностей (Цеха, Юр. лица, Тендеры)."""

    shop_selected = Signal(int)  # уведомляет родительскую форму (например, карточку крана), что выбран цех

    def __init__(self, parent: Optional[QWidget] = None, repo: Optional[ShopsRepository] = None):
        super().__init__(parent)
        self.ui = Ui_f_information_connections()
        self.ui.setupUi(self)

        self.repo = repo or ShopsRepository(ROOT_DIR / "data" / "sandtower.db")
        self._selected_shop_id: Optional[int] = None
        self._open_cards: list[QWidget] = []  # держим ссылки на открытые окна карточек, чтобы не закрылись GC

        self._connect_signals()

    def _connect_signals(self):
        self.ui.pb_choose_shop_or_site.clicked.connect(self._on_choose_shop)
        self.ui.pb_create_shop_or_site.clicked.connect(self._on_create_shop)
        self.ui.pb_create_with_choosen_shop_or_site.clicked.connect(self._on_clone_shop)

    def _on_choose_shop(self):
        shops = self.repo.list_shops()
        if not shops:
            QMessageBox.information(self, "Список пуст", "В базе данных пока нет ни одного цеха или площадки.")
            return

        chosen_id = SearchTableGroupBox.choose(
            parent=self,
            title="Выбор цеха или площадки",
            columns=[
                ("id", "ID"),
                ("kind", "Тип"),
                ("name", "Наименование"),
                ("span", "Пролёт, м"),
                ("rail_type", "Рельс"),
                ("climate_zone", "Климат"),
            ],
            rows=shops,
        )

        if chosen_id is not None:
            self._selected_shop_id = chosen_id
            self.ui.pb_create_with_choosen_shop_or_site.setEnabled(True)
            self.shop_selected.emit(chosen_id)
            self._open_shop_card(chosen_id)

    def _on_create_shop(self):
        self._open_shop_card(None)

    def _on_clone_shop(self):
        if self._selected_shop_id is None:
            return
        new_id = self.repo.clone_shop(self._selected_shop_id)
        if new_id is not None:
            self._open_shop_card(new_id)

    def _open_shop_card(self, shop_id: Optional[int]):
        card = ShopCardWidget(shop_id=shop_id, repo=self.repo)
        card.shop_saved.connect(self._on_shop_saved)
        self._open_cards.append(card)
        card.show()

    def _on_shop_saved(self, shop_id: int):
        self._selected_shop_id = shop_id
        self.ui.pb_create_with_choosen_shop_or_site.setEnabled(True)
        self.shop_selected.emit(shop_id)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = InformationConnectionsWidget()
    w.show()
    sys.exit(app.exec())
