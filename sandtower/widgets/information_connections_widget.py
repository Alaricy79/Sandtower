import shutil
import sys
from pathlib import Path
from typing import Optional

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QApplication, QMessageBox, QWidget

from database.customers_repo import CustomersRepository
from database.shops_repo import ShopsRepository
from database.tenders_repo import TendersRepository
from forms.ui_information_connections_form import Ui_f_information_connections
from my_widgets.search_table_group_box import SearchTableGroupBox
from widgets.customer_card_widget import CustomerCardWidget
from widgets.shop_card_widget import ShopCardWidget
from widgets.tender_card_widget import TenderCardWidget

class InformationConnectionsWidget(QWidget):
    """Диспетчер выбора и создания связанных сущностей (Цеха, Юр. лица, Тендеры)."""

    shop_selected = Signal(int)
    customer_selected = Signal(int)
    tender_selected = Signal(int)

    def __init__(
        self,
        parent: Optional[QWidget] = None,
        shops_repo: Optional[ShopsRepository] = None,
        customers_repo: Optional[CustomersRepository] = None,
        tenders_repo: Optional[TendersRepository] = None,
        focus_type: Optional[str] = None,
        link_mode: bool = False,
        default_customer_id: Optional[int] = None,
    ):
        super().__init__(parent)
        self.ui = Ui_f_information_connections()
        self.ui.setupUi(self)

        db_path = ROOT_DIR / "data" / "sandtower.db"
        self.shops_repo = shops_repo or ShopsRepository(db_path)
        self.customers_repo = customers_repo or CustomersRepository(db_path)
        self.tenders_repo = tenders_repo or TendersRepository(db_path)

        self._link_mode = link_mode
        self._default_customer_id = default_customer_id

        self._selected_shop_id: Optional[int] = None
        self._selected_customer_id: Optional[int] = None
        self._selected_tender_id: Optional[int] = None
        self._open_cards: list[QWidget] = []

        self._connect_signals()

        tab_map = {
            "shop": self.ui.t_real,
            "customer": self.ui.t_legal,
            "tender": self.ui.t_management,
        }
        if focus_type in tab_map:
            self.ui.t_information_connections.setCurrentWidget(tab_map[focus_type])

    def _connect_signals(self):
        # Физические (Цеха / площадки)
        self.ui.pb_choose_shop_or_site.clicked.connect(self._on_choose_shop)
        self.ui.pb_create_shop_or_site.clicked.connect(self._on_create_shop)
        self.ui.pb_create_with_choosen_shop_or_site.clicked.connect(self._on_clone_shop)

        # Юридические (Заказчики / юр. лица)
        self.ui.pb_choose_legal_entity.clicked.connect(self._on_choose_customer)
        self.ui.pb_create_legal_entity.clicked.connect(self._on_create_customer)
        self.ui.pb_create_with_choosen_legal_entity.clicked.connect(self._on_clone_customer)

        # Организационные (Заявки и тендеры)
        self.ui.pb_choose_tender.clicked.connect(self._on_choose_tender)
        self.ui.pb_create_tender.clicked.connect(self._on_create_tender)
        self.ui.pb_create_with_choosen_tender.clicked.connect(self._on_clone_tender)

    def _delete_entity_record(self, entity_folder: str, repo_delete_fn, record_id: int) -> bool:
        """Удаляет запись из БД и папку с её прикреплёнными файлами."""
        try:
            repo_delete_fn(record_id)
            files_dir = ROOT_DIR / "data" / "attachments" / entity_folder / str(record_id)
            if files_dir.exists():
                shutil.rmtree(files_dir, ignore_errors=True)
            return True
        except Exception as exc:
            QMessageBox.warning(self, "Ошибка удаления", f"Не удалось удалить запись:\n{exc}")
            return False

    # ================= ЦЕХА И ПЛОЩАДКИ =================

    def _on_choose_shop(self):
        shops = self.shops_repo.list_shops()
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
            on_delete=lambda rid: self._delete_entity_record("shops", self.shops_repo.delete_shop, rid),
        )

        if chosen_id is not None:
            self._selected_shop_id = chosen_id
            self.ui.pb_create_with_choosen_shop_or_site.setEnabled(True)
            self.shop_selected.emit(chosen_id)
            if self._link_mode:
                self.close()
            else:
                self._open_shop_card(chosen_id)

    def _on_create_shop(self):
        self._open_shop_card(None)

    def _on_clone_shop(self):
        if self._selected_shop_id is None:
            return
        new_id = self.shops_repo.clone_shop(self._selected_shop_id)
        if new_id is not None:
            self._open_shop_card(new_id)

    def _open_shop_card(self, shop_id: Optional[int]):
        if self._link_mode:
            self.hide()
        card = ShopCardWidget(shop_id=shop_id, repo=self.shops_repo)
        if self._link_mode:
            card.setWindowModality(Qt.WindowModality.ApplicationModal)
        card.shop_saved.connect(self._on_shop_saved)
        self._open_cards.append(card)
        card.show()

    def _on_shop_saved(self, shop_id: int):
        self._selected_shop_id = shop_id
        self.ui.pb_create_with_choosen_shop_or_site.setEnabled(True)
        self.shop_selected.emit(shop_id)
        if self._link_mode:
            self.close()

    # ================= ЮРИДИЧЕСКИЕ ЛИЦА =================

    def _on_choose_customer(self):
        customers = self.customers_repo.list_customers()
        if not customers:
            QMessageBox.information(self, "Список пуст", "В базе данных пока нет ни одного юридического лица.")
            return

        chosen_id = SearchTableGroupBox.choose(
            parent=self,
            title="Выбор юридического лица",
            columns=[
                ("id", "ID"),
                ("ownership", "Форма"),
                ("name", "Наименование"),
            ],
            rows=customers,
            on_delete=lambda rid: self._delete_entity_record("customers", self.customers_repo.delete_customer, rid),
        )

        if chosen_id is not None:
            self._selected_customer_id = chosen_id
            self.ui.pb_create_with_choosen_legal_entity.setEnabled(True)
            self.customer_selected.emit(chosen_id)
            if self._link_mode:
                self.close()
            else:
                self._open_customer_card(chosen_id)

    def _on_create_customer(self):
        self._open_customer_card(None)

    def _on_clone_customer(self):
        if self._selected_customer_id is None:
            return
        new_id = self.customers_repo.clone_customer(self._selected_customer_id)
        if new_id is not None:
            self._open_customer_card(new_id)

    def _open_customer_card(self, customer_id: Optional[int]):
        if self._link_mode:
            self.hide()
        card = CustomerCardWidget(customer_id=customer_id, repo=self.customers_repo)
        if self._link_mode:
            card.setWindowModality(Qt.WindowModality.ApplicationModal)
        card.customer_saved.connect(self._on_customer_saved)
        self._open_cards.append(card)
        card.show()

    def _on_customer_saved(self, customer_id: int):
        self._selected_customer_id = customer_id
        self.ui.pb_create_with_choosen_legal_entity.setEnabled(True)
        self.customer_selected.emit(customer_id)
        if self._link_mode:
            self.close()

    # ================= ТЕНДЕРЫ И ЗАЯВКИ =================

    def _on_choose_tender(self):
        tenders = self.tenders_repo.list_tenders()
        if not tenders:
            QMessageBox.information(self, "Список пуст", "В базе данных пока нет ни одного тендера или заявки.")
            return

        chosen_id = SearchTableGroupBox.choose(
            parent=self,
            title="Выбор тендера или заявки",
            columns=[
                ("id", "ID"),
                ("tender_date", "Дата"),
                ("title", "Наименование"),
                ("customer_display", "Заказчик"),
            ],
            rows=tenders,
            on_delete=lambda rid: self._delete_entity_record("tenders", self.tenders_repo.delete_tender, rid),
        )

        if chosen_id is not None:
            self._selected_tender_id = chosen_id
            self.ui.pb_create_with_choosen_tender.setEnabled(True)
            self.tender_selected.emit(chosen_id)
            if self._link_mode:
                self.close()
            else:
                self._open_tender_card(chosen_id)

    def _on_create_tender(self):
        self._open_tender_card(None)

    def _on_clone_tender(self):
        if self._selected_tender_id is None:
            return
        new_id = self.tenders_repo.clone_tender(self._selected_tender_id)
        if new_id is not None:
            self._open_tender_card(new_id)

    def _open_tender_card(self, tender_id: Optional[int]):
        if self._link_mode:
            self.hide()
        card = TenderCardWidget(
            tender_id=tender_id,
            customer_id=self._default_customer_id if tender_id is None else None,
            repo=self.tenders_repo,
        )
        if self._link_mode:
            card.setWindowModality(Qt.WindowModality.ApplicationModal)
        card.tender_saved.connect(self._on_tender_saved)
        self._open_cards.append(card)
        card.show()

    def _on_tender_saved(self, tender_id: int):
        self._selected_tender_id = tender_id
        self.ui.pb_create_with_choosen_tender.setEnabled(True)
        self.tender_selected.emit(tender_id)
        if self._link_mode:
            self.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = InformationConnectionsWidget()
    w.show()
    sys.exit(app.exec())