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
        config_path: str | Path = ROOT_DIR / "config" / "shop_config.json",
        attachments_dir: str | Path = ROOT_DIR / "data" / "attachments",
    ):
        super().__init__(parent)
        self.ui = Ui_Shop_or_site_card_form()
        self.ui.setupUi(self)

        self.repo = repo or ShopsRepository(ROOT_DIR / "data" / "sandtower.db")
        self.config_path = Path(config_path)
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

    def _init_widgets(self):
        # Связываем виджет схемы троллей с виджетом файлов для переброса Drag & Drop со заглушки
        self.ui.gb_shop_feeding.set_drop_target(self.ui.gb_shop_files)

        # Настраиваем разумные диапазоны для геометрии
        self.ui.dsb_span.setRange(0.0, 200.0)
        self.ui.dsb_span.setSingleStep(0.5)

        self.ui.dsb_rail_lenght.setRange(0.0, 5000.0)
        self.ui.dsb_rail_lenght.setSingleStep(1.0)

        self.ui.dsb_rail_level.setRange(-50.0, 150.0)
        self.ui.dsb_rail_level.setSingleStep(0.1)

        # Модель для дерева информационного профиля цеха
        self._profile_model = QStandardItemModel(self)
        self._profile_model.setHorizontalHeaderLabels(["Информационный профиль цеха"])
        self.ui.tw_shop_profile.setModel(self._profile_model)
        self.ui.tw_shop_profile.setEditTriggers(self.ui.tw_shop_profile.EditTrigger.NoEditTriggers)

        # Пролёт: циклическая смена точности 1 -> 2 -> 3 по клику в поле ввода
        self.ui.dsb_span.setRange(0.0, 200.0)
        self.ui.dsb_span.setDecimals(1)
        self.ui.dsb_span.setSingleStep(0.1)
        self.ui.dsb_span.setToolTip("Повысить точность (клик по полю: 0.0 → 0.00 → 0.000)")
        self.ui.dsb_span.lineEdit().setToolTip("Повысить точность (клик по полю: 0.0 → 0.00 → 0.000)")
        self.ui.dsb_span.lineEdit().installEventFilter(self)


    def _load_dictionaries(self):
        """Заполняет выпадающие списки из config JSON."""
        self.ui.cb_rail_type.clear()
        self.ui.cb_clima_zone.clear()
        self.ui.cb_temperature_range.clear()

        if not self.config_path.exists():
            return

        try:
            cfg = json.loads(self.config_path.read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"[ShopCardWidget] Ошибка чтения конфига {self.config_path}: {exc}")
            return

        rails_dict = cfg.get("rails", {})
        if isinstance(rails_dict, dict):
            for prefix, sizes in rails_dict.items():
                sep = "" if prefix.endswith("-") else " "
                for size in sizes:
                    self.ui.cb_rail_type.addItem(f"{prefix}{sep}{size}")

        for climate in cfg.get("climate_types", []):
            self.ui.cb_clima_zone.addItem(str(climate))

        for temp_range in cfg.get("temperature_ranges", []):
            self.ui.cb_temperature_range.addItem(str(temp_range))

    def _connect_signals(self):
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
        # Определяем, сколько знаков после запятой реально у числа (от 1 до 3)
        decimals = 1
        for d in (1, 2, 3):
            if round(span_val, d) == round(span_val, 3):
                decimals = d
                break
        self.ui.dsb_span.setDecimals(decimals)
        self.ui.dsb_span.setSingleStep(10 ** (-decimals))
        self.ui.dsb_span.setValue(span_val)


        self.ui.dsb_span.setValue(float(data.get("span") or 0.0))
        self.ui.dsb_rail_lenght.setValue(float(data.get("rail_length") or 0.0))
        self.ui.dsb_rail_level.setValue(float(data.get("rail_level") or 0.0))

        self._set_combo_text(self.ui.cb_rail_type, data.get("rail_type", ""))
        self._set_combo_text(self.ui.cb_clima_zone, data.get("climate_zone", ""))
        self._set_combo_text(self.ui.cb_temperature_range, data.get("temperature_range", ""))

        scheme_id = data.get("feeding_scheme_id")
        if scheme_id:
            self.ui.gb_shop_feeding.set_data({
                "scheme_id": scheme_id,
                "params": data.get("feeding_params", {}),
            })

        self.ui.gb_shop_files.bind_to_entity(self.attachments_dir, "shops", shop_id)
        self._refresh_profile_tree()

    def eventFilter(self, obj, event):
        if obj is self.ui.dsb_span.lineEdit() and event.type() == QEvent.Type.MouseButtonRelease:
            if event.button() == Qt.MouseButton.LeftButton:
                self._cycle_span_decimals()
        return super().eventFilter(obj, event)

    def _cycle_span_decimals(self):
        """Переключает точность пролёта по кругу: 1 -> 2 -> 3 -> 1 знаков после запятой."""
        current = self.ui.dsb_span.decimals()
        next_decimals = 1 if current >= 3 else current + 1
        self.ui.dsb_span.setDecimals(next_decimals)
        # Подстраиваем шаг стрелочек под текущую точность (0.1 / 0.01 / 0.001)
        self.ui.dsb_span.setSingleStep(10 ** (-next_decimals))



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

    def _refresh_profile_tree(self):
        """Строит 3 основные ветки дерева: Тендеры, Заказчики, Краны."""
        self._profile_model.removeRows(0, self._profile_model.rowCount())
        if self._shop_id is None:
            return

        profile = self.repo.get_shop_profile_tree(self._shop_id)

        branches = [
            ("Тендеры", profile.get("tenders", [])),
            ("Заказчики", profile.get("customers", [])),
            ("Краны", profile.get("cranes", [])),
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

        self.ui.tw_shop_profile.expandAll()

    def save_shop(self):
        """Собирает данные с формы и сохраняет запись в SQLite."""
        if self._shop_id is None:
            return

        feeding_data = self.ui.gb_shop_feeding.get_data()

        payload = {
            "name": self.ui.le_shop_name.text().strip() or f"Цех #{self._shop_id}",
            "is_site": self.ui.rb_site.isChecked(),
            "span": self.ui.dsb_span.value(),
            "rail_length": self.ui.dsb_rail_lenght.value(),
            "rail_level": self.ui.dsb_rail_level.value(),
            "rail_type": self.ui.cb_rail_type.currentText(),
            "climate_zone": self.ui.cb_clima_zone.currentText(),
            "temperature_range": self.ui.cb_temperature_range.currentText(),
            "feeding_scheme_id": feeding_data.get("scheme_id"),
            "feeding_params": feeding_data.get("params", {}),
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
