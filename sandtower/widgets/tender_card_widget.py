import shutil
import sys
from pathlib import Path
from typing import Optional

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from PySide6.QtCore import QDate, Qt, Signal
from PySide6.QtWidgets import QApplication, QMessageBox, QWidget

from database.tenders_repo import TendersRepository
from forms.ui_tender_card_form import Ui_tender_card_form


class TenderCardWidget(QWidget):
    """
    Карточка тендера / заявки.
    - При tender_id=None создаёт черновик в БД и присваивает ID.
    - При tender_id=<int> загружает существующую запись из БД.
    """

    tender_saved = Signal(int)
    tender_deleted = Signal(int)

    def __init__(
        self,
        parent: Optional[QWidget] = None,
        tender_id: Optional[int] = None,
        customer_id: Optional[int] = None,
        repo: Optional[TendersRepository] = None,
        attachments_dir: str | Path = ROOT_DIR / "data" / "attachments",
    ):
        super().__init__(parent)
        self.ui = Ui_tender_card_form()
        self.ui.setupUi(self)

        self.repo = repo or TendersRepository(ROOT_DIR / "data" / "sandtower.db")
        self.attachments_dir = Path(attachments_dir)

        self._tender_id: Optional[int] = None
        self._is_new_draft: bool = False

        self._init_widgets()
        self._connect_signals()

        if tender_id is None:
            new_id = self.repo.create_draft_tender(customer_id=customer_id)
            self._is_new_draft = True
            self.load_tender(new_id)
        else:
            self._is_new_draft = False
            self.load_tender(tender_id)

    def _init_widgets(self):
        self.ui.dateEdit.setCalendarPopup(True)
        self.ui.dateEdit.setDisplayFormat("dd.MM.yyyy")
        self.ui.dateEdit.setDate(QDate.currentDate())

    def _connect_signals(self):
        self.ui.gb_profile.link_requested.connect(self._on_profile_link_requested)
        self.ui.pb_save_tender.clicked.connect(self.save_tender)
        self.ui.pb_delete_tender.clicked.connect(self.delete_tender)

    def _on_profile_link_requested(self, target_type: str):
        """Обрабатывает двойной клик по корневым веткам профиля тендера."""
        if self._tender_id is None:
            return

        if target_type == "customer":
            from widgets.information_connections_widget import InformationConnectionsWidget

            dlg = InformationConnectionsWidget(focus_type="customer", link_mode=True)
            dlg.setWindowModality(Qt.WindowModality.ApplicationModal)

            def on_cust_linked(cust_id: int):
                self.repo.set_customer(self._tender_id, cust_id)
                self.ui.gb_profile.refresh()

            dlg.customer_selected.connect(on_cust_linked)
            self._link_dialog = dlg
            dlg.show()

        elif target_type == "shop":
            from widgets.information_connections_widget import InformationConnectionsWidget

            dlg = InformationConnectionsWidget(focus_type="shop", link_mode=True)
            dlg.setWindowModality(Qt.WindowModality.ApplicationModal)

            def on_shop_linked(shop_id: int):
                self.repo.link_shop(self._tender_id, shop_id)
                self.ui.gb_profile.refresh()

            dlg.shop_selected.connect(on_shop_linked)
            self._link_dialog = dlg
            dlg.show()

        elif target_type == "crane":
            QMessageBox.information(
                self,
                "В разработке",
                "Создание и привязка кранов к тендеру появится после реализации карточки крана.",
            )



    def load_tender(self, tender_id: int):
        """Загружает данные тендера из БД в форму и привязывает папку файлов."""
        data = self.repo.get_tender(tender_id)
        if not data:
            QMessageBox.warning(self, "Ошибка", f"Тендер с ID={tender_id} не найден в базе данных.")
            return

        self._tender_id = tender_id
        self.ui.lb_tender_id.setText(f"{tender_id:06d}")
        self.ui.le_tender_name.setText(data.get("title", ""))

        date_str = data.get("tender_date", "")
        parsed_date = QDate.fromString(date_str, "yyyy-MM-dd")
        if parsed_date.isValid():
            self.ui.dateEdit.setDate(parsed_date)
        else:
            self.ui.dateEdit.setDate(QDate.currentDate())

        self.ui.gb_tender_files.bind_to_entity(self.attachments_dir, "tenders", tender_id)

        def _load_tender_branches(tid: int):
            p = self.repo.get_tender_profile_tree(tid)
            return [
                ("customer", "Заказчик", p.get("customer", [])),
                ("crane", "Краны", p.get("cranes", [])),
                ("shop", "Цеха", p.get("shops", [])),
            ]

        self.ui.gb_profile.bind_profile("tender", tender_id, _load_tender_branches)

    def save_tender(self):
        """Сохраняет карточку тендера в SQLite."""
        if self._tender_id is None:
            return

        payload = {
            "title": self.ui.le_tender_name.text().strip() or f"Тендер #{self._tender_id}",
            "tender_date": self.ui.dateEdit.date().toString("yyyy-MM-dd"),
            "files": self.ui.gb_tender_files.get_file_names(),
        }

        self.repo.save_tender(self._tender_id, payload)
        self._is_new_draft = False
        self.tender_saved.emit(self._tender_id)
        QMessageBox.information(
            self, "Сохранено", f"Карточка тендера (ID: {self._tender_id:06d}) успешно сохранена."
        )

    def delete_tender(self):
        """Удаляет тендер из БД и его папку вложений."""
        if self._tender_id is None:
            return

        reply = QMessageBox.question(
            self,
            "Удаление карточки",
            f"Удалить тендер «{self.ui.le_tender_name.text()}» (ID: {self._tender_id:06d}) и все его файлы?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply != QMessageBox.StandardButton.Yes:
            return

        deleted_id = self._tender_id
        self.repo.delete_tender(deleted_id)

        tender_files_dir = self.attachments_dir / "tenders" / str(deleted_id)
        if tender_files_dir.exists():
            shutil.rmtree(tender_files_dir, ignore_errors=True)

        self._tender_id = None
        self.tender_deleted.emit(deleted_id)
        self.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    card = TenderCardWidget()
    card.show()
    sys.exit(app.exec())
