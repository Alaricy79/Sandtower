import json
import shutil
import sys
from pathlib import Path
from typing import Optional

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from PySide6.QtCore import QEvent, Qt, Signal
from PySide6.QtGui import QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QApplication, QMessageBox, QWidget

from database.shops_repo import ShopsRepository
from forms.ui_shop_card_form import Ui_Shop_or_site_card_form


class ShopCardWidget(QWidget):
    """
    Карточка цеха / площадки.
    - При передаче shop_id=None автоматически создаёт черновик в БД и присваивает ID.
    - При передаче shop_id=<int> загружает существующую запись из БД.
    """

    shop_saved = Signal(int)      # испускается после сохранения (передаёт shop_id)
    shop_deleted = Signal(int)    # испускается после удаления (передаёт shop_id)

    def __init__(
        self,
        parent: Optional[QWidget] = None,
        shop_id: Optional[int] = None,
        repo: Optional[ShopsRepository] = None,
        configs_dir: str | Path = ROOT_DIR / "configs",
        attachments_dir: str | Path = ROOT_DIR / "data" / "attachments",
    ):
        super().__init__(parent)
        self.ui = Ui_Shop_or_site_card_form()
        self.ui.setupUi(self)

        self.repo = repo or ShopsRepository(ROOT_DIR / "data" / "sandtower.db")
        self.configs_dir = Path(configs_dir)
        self.attachments_dir = Path(attachments_dir)

        self._shop_id: Optional[int] = None
        self._is_new_draft: bool = False

        self._init_widgets()
        self._load_dictionaries()
        self._connect_signals()

        # Открываем существующий цех или создаём новый с немедленным ID
        if shop_id is None:
            new_id = self.repo.create_draft_shop()
            self._is_new_draft = True
            self.load_shop(new_id)
        else:
            self._is_new_draft = False
            self.load_shop(shop_id)

    def _on_profile_link_requested(self, target_type: str):
        if self._shop_id is None:
            return

        if target_type == "customer":
            from widgets.information_connections_widget import InformationConnectionsWidget

            dlg = InformationConnectionsWidget(focus_type="customer", link_mode=True)
            dlg.setWindowModality(Qt.WindowModality.ApplicationModal)

            def on_linked(customer_id: int):
                self.repo.link_customer(self._shop_id, customer_id)
                self.ui.gb_profile.refresh()

            dlg.customer_selected.connect(on_linked)
            self._link_dialog = dlg
            dlg.show()

        elif target_type == "tender":
            from database.tenders_repo import TendersRepository
            from widgets.information_connections_widget import InformationConnectionsWidget

            dlg = InformationConnectionsWidget(focus_type="tender", link_mode=True)
            dlg.setWindowModality(Qt.WindowModality.ApplicationModal)

            def on_tender_linked(tender_id: int):
                t_repo = TendersRepository(self.repo.db_path)
                t_data = t_repo.get_tender(tender_id)
                # Если у тендера есть заказчик — связываем его с текущим цехом
                if t_data and t_data.get("customer_id"):
                    self.repo.link_customer(self._shop_id, int(t_data["customer_id"]))
                self.ui.gb_profile.refresh()
                QMessageBox.information(
                    self,
                    "Тендер выбран",
                    "Тендер выбран. Чтобы он отображался в ветке «Тендеры» этого цеха, "
                    "привяжите к нему кран с указанием данного цеха.",
                )

            dlg.tender_selected.connect(on_tender_linked)
            self._link_dialog = dlg
            dlg.show()

        else:
            QMessageBox.information(
                self,
                "В разработке",
                f"Привязка сущности «{target_type}» напрямую из профиля будет доступна после создания карточки крана.",
            )


    def _init_widgets(self):
        # Связываем виджет схемы троллей с виджетом файлов для переброса Drag & Drop со заглушки
        self.ui.gb_shop_feeding.set_drop_target(self.ui.gb_shop_files)

        # Настраиваем разумные диапазоны для геометрии
        self.ui.dsb_span.setRange(0.0, 200.0)

        self.ui.dsb_rail_lenght.setRange(0.0, 5000.0)
        self.ui.dsb_rail_lenght.setSingleStep(1.0)

        self.ui.dsb_rail_level.setRange(-50.0, 150.0)
        self.ui.dsb_rail_level.setSingleStep(0.1)

        # Индикатор-переключатель точности пролёта (lb_span_precision)
        self.ui.lb_span_precision.setCursor(Qt.CursorShape.PointingHandCursor)
        self.ui.lb_span_precision.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.ui.lb_span_precision.setMinimumWidth(42)
        self.ui.lb_span_precision.setStyleSheet("""
            QLabel {
                background-color: rgb(170, 0, 255);
                color: #ffffff;
                font-weight: 700;
                border-radius: 3px;
                padding: 2px 5px;
            }
        """)
        self.ui.lb_span_precision.setToolTip("Повысить точность (клик: 0.0 → 0.00 → 0.000)")
        self.ui.lb_span_precision.installEventFilter(self)
        self._apply_span_precision(1)

    def _load_dictionaries(self):
        """Заполняет выпадающие списки из всех JSON-файлов в папке configs."""
        self.ui.cb_rail_type.clear()
        self.ui.cb_clima_zone.clear()
        self.ui.cb_temperature_range.clear()
        self.ui.cb_current_type.clear()

        if not self.configs_dir.exists():
            print(f"[ShopCardWidget] Папка конфигов не найдена: {self.configs_dir}")
            return

        json_files = (
            [self.configs_dir]
            if self.configs_dir.is_file()
            else sorted(self.configs_dir.glob("*.json"))
        )

        merged_cfg: dict = {}
        for jf in json_files:
            try:
                data = json.loads(jf.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    merged_cfg.update(data)
            except Exception as exc:
                print(f"[ShopCardWidget] Ошибка чтения конфига {jf}: {exc}")

        # 1. Типы рельсов -> cb_rail_type
        rails_dict = merged_cfg.get("rails", {})
        if isinstance(rails_dict, dict):
            for prefix, sizes in rails_dict.items():
                sep = "" if prefix.endswith("-") else " "
                for size in sizes:
                    self.ui.cb_rail_type.addItem(f"{prefix}{sep}{size}")

        # 2. Климатическая зона -> cb_clima_zone
        for climate in merged_cfg.get("climate_types", []):
            self.ui.cb_clima_zone.addItem(str(climate))

        # 3. Температурный диапазон -> cb_temperature_range
        for temp_range in merged_cfg.get("temperature_ranges", []):
            self.ui.cb_temperature_range.addItem(str(temp_range))

        # 4. Тип электричества -> cb_current_type
        for current_type in merged_cfg.get("currents", []):
            self.ui.cb_current_type.addItem(str(current_type))

    def _connect_signals(self):
        self.ui.gb_profile.link_requested.connect(self._on_profile_link_requested)
        self.ui.pb_save_shop.clicked.connect(self.save_shop)
        self.ui.pb_delete_shop.clicked.connect(self.delete_shop)

    # ================= ЗАГРУЗКА, СОХРАНЕНИЕ И УДАЛЕНИЕ =================

    def load_shop(self, shop_id: int):
        """Загружает данные цеха из БД в форму и привязывает папку файлов."""
        data = self.repo.get_shop(shop_id)
        if not data:
            QMessageBox.warning(self, "Ошибка", f"Запись цеха с ID={shop_id} не найдена в базе данных.")
            return

        self._shop_id = shop_id
        self.ui.lb_shop_id.setText(f"{shop_id:06d}")
        self.ui.le_shop_name.setText(data.get("name", ""))

        is_site = bool(data.get("is_site", 0))
        self.ui.rb_site.setChecked(is_site)
        self.ui.rb_shop.setChecked(not is_site)

        span_val = float(data.get("span") or 0.0)
        decimals = 1
        for d in (1, 2, 3):
            if round(span_val, d) == round(span_val, 3):
                decimals = d
                break
        self._apply_span_precision(decimals)
        self.ui.dsb_span.setValue(span_val)

        self.ui.dsb_rail_lenght.setValue(float(data.get("rail_length") or 0.0))
        self.ui.dsb_rail_level.setValue(float(data.get("rail_level") or 0.0))

        self._set_combo_text(self.ui.cb_rail_type, data.get("rail_type", ""))
        self._set_combo_text(self.ui.cb_clima_zone, data.get("climate_zone", ""))
        self._set_combo_text(self.ui.cb_temperature_range, data.get("temperature_range", ""))
        self._set_combo_text(self.ui.cb_current_type, data.get("current_type", ""))

        # Загружаем схему троллей, ссылку на SVG и все размеры
        feeding_data = data.get("feeding_data") or {}
        if feeding_data.get("scheme_id") or feeding_data.get("svg_file"):
            self.ui.gb_shop_feeding.set_data(feeding_data)

        self.ui.gb_shop_files.bind_to_entity(self.attachments_dir, "shops", shop_id)

        def _load_shop_branches(sid: int):
            p = self.repo.get_shop_profile_tree(sid)
            return [
                ("tender", "Тендеры", p.get("tenders", [])),
                ("customer", "Заказчики", p.get("customers", [])),
                ("crane", "Краны", p.get("cranes", [])),
            ]

        self.ui.gb_profile.bind_profile("shop", shop_id, _load_shop_branches)

    def eventFilter(self, obj, event):
        if obj is self.ui.lb_span_precision and event.type() == QEvent.Type.MouseButtonRelease:
            if event.button() == Qt.MouseButton.LeftButton:
                self._cycle_span_decimals()
                return True
        return super().eventFilter(obj, event)

    def _cycle_span_decimals(self):
        """Переключает точность пролёта по кругу: 1 -> 2 -> 3 -> 1 знаков после запятой."""
        current = self.ui.dsb_span.decimals()
        next_decimals = 1 if current >= 3 else current + 1
        self._apply_span_precision(next_decimals)

    def _apply_span_precision(self, decimals: int):
        """Применяет выбранную точность к полю пролёта и обновляет текст индикатора."""
        self.ui.dsb_span.setDecimals(decimals)
        self.ui.dsb_span.setSingleStep(10 ** (-decimals))
        self.ui.lb_span_precision.setText(f"0.{'0' * decimals}")

    @staticmethod
    def _set_combo_text(combo, value: str):
        if not value:
            return
        idx = combo.findText(value)
        if idx >= 0:
            combo.setCurrentIndex(idx)
        else:
            combo.addItem(value)
            combo.setCurrentText(value)

    def save_shop(self):
        """Собирает данные с формы и сохраняет запись в SQLite."""
        if self._shop_id is None:
            return

        payload = {
            "name": self.ui.le_shop_name.text().strip() or f"Цех #{self._shop_id}",
            "is_site": self.ui.rb_site.isChecked(),
            "span": self.ui.dsb_span.value(),
            "rail_length": self.ui.dsb_rail_lenght.value(),
            "rail_level": self.ui.dsb_rail_level.value(),
            "rail_type": self.ui.cb_rail_type.currentText(),
            "climate_zone": self.ui.cb_clima_zone.currentText(),
            "temperature_range": self.ui.cb_temperature_range.currentText(),
            "current_type": self.ui.cb_current_type.currentText(),
            "feeding_data": self.ui.gb_shop_feeding.get_data(),
            "files": self.ui.gb_shop_files.get_file_names(),
        }

        self.repo.save_shop(self._shop_id, payload)
        self._is_new_draft = False
        self.shop_saved.emit(self._shop_id)
        QMessageBox.information(self, "Сохранено", f"Данные карточки (ID: {self._shop_id:06d}) успешно сохранены.")

    def delete_shop(self):
        """Удаляет цех из БД и его папку с прикреплёнными файлами."""
        if self._shop_id is None:
            return

        reply = QMessageBox.question(
            self,
            "Удаление карточки",
            f"Удалить запись «{self.ui.le_shop_name.text()}» (ID: {self._shop_id:06d}) и все её файлы?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply != QMessageBox.StandardButton.Yes:
            return

        deleted_id = self._shop_id
        self.repo.delete_shop(deleted_id)

        shop_files_dir = self.attachments_dir / "shops" / str(deleted_id)
        if shop_files_dir.exists():
            shutil.rmtree(shop_files_dir, ignore_errors=True)

        self._shop_id = None
        self.shop_deleted.emit(deleted_id)
        self.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    card = ShopCardWidget(shop_id=3)
    card.show()
    sys.exit(app.exec())
