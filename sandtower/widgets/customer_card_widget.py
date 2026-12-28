import json
import shutil
import sys
from pathlib import Path
from typing import Optional

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QApplication, QMessageBox, QWidget

from database.customers_repo import CustomersRepository
from forms.ui_customer_card_form import Ui_customer_card_form
import shutil

ATT_DIR = ROOT_DIR / "data" / "attachments"


DEFAULT_OWNERSHIPS = ["ООО", "АО", "ПАО", "ИП", "ФГУП", "МУП", "ЗАО", "НКО"]


def _delete_entity_record(self, entity_folder: str, repo_delete_fn, record_id: int) -> bool:
    """Удаляет запись из БД и папку с её файлами."""
    try:
        repo_delete_fn(record_id)
        files_dir = ROOT_DIR / "data" / "attachments" / entity_folder / str(record_id)
        if files_dir.exists():
            shutil.rmtree(files_dir, ignore_errors=True)
        return True
    except Exception as exc:
        QMessageBox.warning(self, "Ошибка удаления", f"Не удалось удалить запись:\n{exc}")
        return False



class CustomerCardWidget(QWidget):
    """
    Карточка заказчика / юридического лица.
    - При customer_id=None автоматически создаёт черновик в БД и присваивает ID.
    - При customer_id=<int> загружает существующую запись из БД.
    """

    customer_saved = Signal(int)
    customer_deleted = Signal(int)

    def __init__(
        self,
        parent: Optional[QWidget] = None,
        customer_id: Optional[int] = None,
        repo: Optional[CustomersRepository] = None,
        configs_dir: str | Path = ROOT_DIR / "configs",
        attachments_dir: str | Path = ROOT_DIR / "data" / "attachments",
    ):
        super().__init__(parent)
        self.ui = Ui_customer_card_form()
        self.ui.setupUi(self)

        self.repo = repo or CustomersRepository(ROOT_DIR / "data" / "sandtower.db")
        self.configs_dir = Path(configs_dir)
        self.attachments_dir = Path(attachments_dir)

        self._customer_id: Optional[int] = None
        self._is_new_draft: bool = False

        self._load_dictionaries()
        self._connect_signals()

        if customer_id is None:
            new_id = self.repo.create_draft_customer()
            self._is_new_draft = True
            self.load_customer(new_id)
        else:
            self._is_new_draft = False
            self.load_customer(customer_id)


    def _load_dictionaries(self):
        """Загружает формы собственности из configs/ (ключ 'ownership_types') или берёт стандартный список."""
        self.ui.cb_ownership.clear()
        items = list(DEFAULT_OWNERSHIPS)

        if self.configs_dir.exists():
            json_files = (
                [self.configs_dir]
                if self.configs_dir.is_file()
                else sorted(self.configs_dir.glob("*.json"))
            )
            for jf in json_files:
                try:
                    data = json.loads(jf.read_text(encoding="utf-8"))
                    if isinstance(data, dict) and "ownership_types" in data:
                        items = [str(x) for x in data["ownership_types"]]
                        break
                except Exception as exc:
                    print(f"[CustomerCardWidget] Ошибка чтения конфига {jf}: {exc}")

        for ownership in items:
            self.ui.cb_ownership.addItem(ownership)

    def _connect_signals(self):
        self.ui.gb_profile.link_requested.connect(self._on_profile_link_requested)
        self.ui.pb_save_customer.clicked.connect(self.save_customer)
        self.ui.pb_delete_customer.clicked.connect(self.delete_customer)

    def load_customer(self, customer_id: int):
        """Загружает данные заказчика из БД в форму и привязывает папку файлов."""
        data = self.repo.get_customer(customer_id)
        if not data:
            QMessageBox.warning(self, "Ошибка", f"Заказчик с ID={customer_id} не найден в базе данных.")
            return

        self._customer_id = customer_id
        self.ui.lb_customer_id.setText(f"{customer_id:06d}")
        self.ui.le_customer_name.setText(data.get("name", ""))

        ownership = data.get("ownership", "")
        if ownership:
            idx = self.ui.cb_ownership.findText(ownership)
            if idx >= 0:
                self.ui.cb_ownership.setCurrentIndex(idx)
            else:
                self.ui.cb_ownership.addItem(ownership)
                self.ui.cb_ownership.setCurrentText(ownership)

        self.ui.gb_customer_files.bind_to_entity(self.attachments_dir, "customers", customer_id)

        def _load_customer_branches(cid: int):
            p = self.repo.get_customer_profile_tree(cid)
            return [
                ("crane", "Краны", p.get("cranes", [])),
                ("tender", "Тендеры", p.get("tenders", [])),
                ("shop", "Цеха", p.get("shops", [])),
            ]

        self.ui.gb_profile.bind_profile("customer", customer_id, _load_customer_branches)


    def _refresh_profile_tree(self):
        """Строит 3 ветки профиля: Краны, Тендеры, Цеха."""
        self._profile_model.removeRows(0, self._profile_model.rowCount())
        if self._customer_id is None:
            return

        profile = self.repo.get_customer_profile_tree(self._customer_id)

        branches = [
            ("Краны", profile.get("cranes", [])),
            ("Тендеры", profile.get("tenders", [])),
            ("Цеха", profile.get("shops", [])),
        ]

        for branch_title, items in branches:
            root_item = QStandardItem(f"{branch_title} ({len(items)})")
            font = root_item.font()
            font.setBold(True)
            root_item.setFont(font)

            if items:
                for text in items:
                    root_item.appendRow(QStandardItem(text))
            else:
                empty_item = QStandardItem("— нет записей —")
                empty_item.setForeground(Qt.GlobalColor.gray)
                root_item.appendRow(empty_item)

            self._profile_model.appendRow(root_item)

        self.ui.tw_customer_profile.expandAll()

    def save_customer(self):
        """Сохраняет карточку заказчика в SQLite."""
        if self._customer_id is None:
            return

        payload = {
            "name": self.ui.le_customer_name.text().strip() or f"Заказчик #{self._customer_id}",
            "ownership": self.ui.cb_ownership.currentText(),
            "files": self.ui.gb_customer_files.get_file_names(),
        }

        self.repo.save_customer(self._customer_id, payload)
        self._is_new_draft = False
        self.customer_saved.emit(self._customer_id)
        QMessageBox.information(
            self, "Сохранено", f"Карточка заказчика (ID: {self._customer_id:06d}) успешно сохранена."
        )

    def delete_customer(self):
        """Удаляет заказчика из БД и его папку вложений."""
        if self._customer_id is None:
            return

        reply = QMessageBox.question(
            self,
            "Удаление карточки",
            f"Удалить заказчика «{self.ui.le_customer_name.text()}» (ID: {self._customer_id:06d}) и все его файлы?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply != QMessageBox.StandardButton.Yes:
            return

        deleted_id = self._customer_id
        self.repo.delete_customer(deleted_id)

        cust_files_dir = self.attachments_dir / "customers" / str(deleted_id)
        if cust_files_dir.exists():
            shutil.rmtree(cust_files_dir, ignore_errors=True)

        self._customer_id = None
        self.customer_deleted.emit(deleted_id)
        self.close()

    def _on_profile_link_requested(self, target_type: str):
        if self._customer_id is None:
            return

        if target_type == "shop":
            from database.shops_repo import ShopsRepository
            from widgets.information_connections_widget import InformationConnectionsWidget

            dlg = InformationConnectionsWidget(focus_type="shop", link_mode=True)
            dlg.setWindowModality(Qt.WindowModality.ApplicationModal)

            def on_shop_linked(shop_id: int):
                ShopsRepository(self.repo.db_path).link_customer(shop_id, self._customer_id)
                self.ui.gb_profile.refresh()

            dlg.shop_selected.connect(on_shop_linked)
            self._link_dialog = dlg
            dlg.show()

        elif target_type == "tender":
            from database.tenders_repo import TendersRepository
            from widgets.information_connections_widget import InformationConnectionsWidget

            dlg = InformationConnectionsWidget(
                focus_type="tender",
                link_mode=True,
                default_customer_id=self._customer_id,
            )
            dlg.setWindowModality(Qt.WindowModality.ApplicationModal)

            def on_tender_linked(tender_id: int):
                TendersRepository(self.repo.db_path).set_customer(tender_id, self._customer_id)
                self.ui.gb_profile.refresh()

            dlg.tender_selected.connect(on_tender_linked)
            self._link_dialog = dlg
            dlg.show()


        else:
            QMessageBox.information(
                self,
                "В разработке",
                f"Привязка сущности «{target_type}» напрямую из профиля будет доступна после создания карточки крана.",
            )



if __name__ == "__main__":
    app = QApplication(sys.argv)
    card = CustomerCardWidget()
    card.show()
    sys.exit(app.exec())
