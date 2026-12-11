"""Главное окно с четырьмя страницами исходных данных."""

import ast
import json
from html import escape
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGroupBox, QMainWindow, QMessageBox
from crane import crane

from .forms.ui_main_window import Ui_MainWindow
from .database import DatabaseManager, DatabaseWindow, WorkshopWindow
from .widgets.additional_parameters_widget import AdditionalParametersWidget
from .widgets.base_crane_parameters_widget import BaseCraneParametersWidget
from .widgets.crane_standards_widget import CraneStandardsWidget
from .widgets.shop_env_widget import ShopEnvWidget


class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.database = DatabaseManager()
        self.current_crane_id = None
        self.current_workshop_id = None
        self.shop_environment = ShopEnvWidget(self.ui.tab_shop_environment)
        self.crane_parameters = BaseCraneParametersWidget(self.ui.tab_crane_parameters)
        self.additional_parameters = AdditionalParametersWidget(self.ui.tab_additional_parameters)
        self.crane_standards = CraneStandardsWidget(self.ui.tab_crane_standards)

        self.ui.verticalLayout_shop_environment.addWidget(self.shop_environment)
        self.ui.verticalLayout_crane_parameters.addWidget(self.crane_parameters)
        self.ui.verticalLayout_additional_parameters.addWidget(self.additional_parameters)
        self.ui.verticalLayout_crane_standards.addWidget(self.crane_standards)
        # Условия цеха и пролёт редактируются только в карточке цеха.
        self.shop_environment.setEnabled(False)
        self.crane_parameters.ui.dsb_span.setEnabled(False)

        # Задаём стиль непосредственно группам: так заголовки остаются жирными
        # и не меняют начертание названий компонентов внутри групп.
        for page in (
            self.shop_environment,
            self.crane_parameters,
            self.additional_parameters,
            self.crane_standards,
        ):
            for group_box in page.findChildren(QGroupBox):
                group_box.setStyleSheet("QGroupBox::title { font-weight: 700; }")

        aux_toggle = self.crane_parameters.ui.cb_has_aux_hoist
        aux_toggle.toggled.connect(self.additional_parameters.set_aux_hoist_enabled)
        aux_toggle.toggled.connect(self.crane_standards.set_aux_hoist_enabled)
        self.additional_parameters.set_aux_hoist_enabled(aux_toggle.isChecked())
        self.crane_standards.set_aux_hoist_enabled(aux_toggle.isChecked())

        self.additional_parameters.defaults_requested.connect(self.load_additional_defaults)
        self.crane_standards.defaults_requested.connect(self.load_standard_defaults)
        self.validated_data = None
        for widget in (self.shop_environment, self.crane_parameters, self.additional_parameters, self.crane_standards):
            widget.data_changed.connect(self._inputs_changed)
        self.input_data = {}
        self._inputs_changed()
        self.ui.pb_fill_defaults.clicked.connect(self.fill_all_defaults)
        self.ui.pb_save_to_database.clicked.connect(self.save_crane_to_database)
        self.ui.pb_create_new_crane.clicked.connect(self.create_new_crane)
        self.ui.pb_save_as_new_crane.clicked.connect(
            lambda: self.save_crane_to_database(as_new=True)
        )
        self.ui.pb_open_database.clicked.connect(self.open_database_window)
        self.ui.pb_select_workshop.clicked.connect(self.open_workshop_window)

    def collect_input_data(self) -> dict:
        """Объединяет данные всех четырёх страниц по ключам input_description."""
        data = {item.name: None for item in crane.crane_ptah_template_dataset}
        for widget in (self.shop_environment, self.crane_parameters, self.additional_parameters, self.crane_standards):
            data.update(widget.get_data())
        return data

    def _process_crane_data(self, input_data: dict):
        """Обрабатывает только поля выбранной конфигурации крана."""
        dataset = crane.crane_ptah_template_dataset
        if not self.crane_parameters.ui.cb_has_aux_hoist.isChecked():
            dataset = {item for item in dataset if "aux" not in item.name}
        fields = {item.name for item in dataset}
        processor = crane.PP(dataset)
        processor.fit({key: value for key, value in input_data.items() if key in fields})
        processor.process()
        return processor

    def _inputs_changed(self, *_):
        self.input_data = self.collect_input_data()
        if self.validated_data is not None:
            self.validated_data = None
            self.ui.tb_input_summary.clear()
            self.ui.statusbar.showMessage("Параметры изменились. Нажмите «Сохранить» для повторной проверки.")

    def _calculate_defaults(self):
        return self.crane_parameters.calculate_defaults()

    def fill_all_defaults(self):
        """Вычисляет один набор Crane-дефолтов и применяет его на всех страницах."""
        input_data = self.crane_parameters._build_base_input_data()
        for key in (
            "bridge_mod", "trolley_mod", "aux_mod", "hoist_speed", "aux_hoist_speed",
            "bridge_speed", "trolley_speed",
        ):
            input_data[key] = None
        if self.crane_parameters.ui.cb_has_aux_hoist.isChecked():
            input_data["aux_height"] = None

        try:
            processor = self._process_crane_data(input_data)
        except Exception as error:
            QMessageBox.warning(
                self,
                "Не удалось заполнить умолчания",
                f"Crane не смог вычислить значения. Проверьте обязательные параметры крана:\n{error}",
            )
            return

        defaults = processor.result_data
        self.shop_environment.apply_defaults(defaults)
        self.crane_parameters.apply_defaults(defaults)
        for group in self.additional_parameters.GROUPS:
            self.additional_parameters.apply_defaults(defaults, group)
        for group in self.crane_standards.GROUP_FIELDS:
            self.crane_standards.apply_defaults(defaults, group)
        self.ui.statusbar.showMessage("Умолчания Crane применены ко всем формам.")

    def load_additional_defaults(self, group: str):
        result = self._calculate_defaults()
        if result:
            self.additional_parameters.apply_defaults(result, group)

    def load_standard_defaults(self, group: str):
        result = self._calculate_defaults()
        if result:
            self.crane_standards.apply_defaults(result, group)

    def save_and_validate_inputs(self) -> bool:
        """Формирует имя, проверяет параметры и обновляет сводку."""
        self.ui.le_this_crane_name.setText(self._generate_crane_name())
        input_data = self.collect_input_data()
        try:
            processor = self._process_crane_data(input_data)
        except Exception as error:
            self.validated_data = None
            self.ui.tb_input_summary.clear()
            QMessageBox.warning(
                self,
                "Ошибка проверки исходных данных",
                f"Crane не принял введённые параметры:\n{error}",
            )
            return False

        # Сохраняем полный набор полей, включая None, и используем
        # вычисленные Crane значения там, где обработчик подставил умолчания.
        self.validated_data = {
            key: processor.result_data.get(key, value)
            for key, value in input_data.items()
        }
        self.input_data = dict(self.validated_data)
        self.ui.tb_input_summary.setHtml(self._build_summary_html(self.validated_data))
        self.ui.statusbar.showMessage("Проверка Crane пройдена; сводка и JSON обновлены.")
        return True

    def _generate_crane_name(self) -> str:
        """Собирает короткое имя крана из основных полей формы."""
        ui = self.crane_parameters.ui
        capacity = f"{ui.dsb_cap.value():g}"
        if ui.cb_has_aux_hoist.isChecked():
            capacity += f" / {ui.dsb_aux_cap.value():g}"
        span = f"{ui.dsb_span.value():g}"
        mode = ui.sb_mod.value()
        return (
            f"Кран мостовой двухбалочный, г/п {capacity} т, "
            f"пролёт {span} м, режим A{mode}"
        )

    def save_crane_to_database(self, as_new: bool = False):
        """Проверяет и сохраняет запись; при as_new всегда выдаёт новый ID."""
        if self.current_workshop_id is None:
            QMessageBox.warning(
                self,
                "Не выбран цех",
                "Сначала выберите существующий цех или создайте его из текущих условий.",
            )
            return
        if not self.save_and_validate_inputs():
            return
        name = self.ui.le_this_crane_name.text().strip()
        if not name:
            QMessageBox.warning(self, "Не указано название", "Введите название крана перед сохранением.")
            self.ui.le_this_crane_name.setFocus()
            return

        form_data = self.collect_input_data()
        form_data["_form_state"] = {
            "current": self.shop_environment.ui.cb_current.currentText(),
            "feeding": self.shop_environment.ui.cb_crane_feeding.currentText(),
            "has_aux_hoist": self.crane_parameters.ui.cb_has_aux_hoist.isChecked(),
            "speed_unit": "м/с" if self.crane_parameters.ui.pb_x60.isChecked() else "м/мин",
        }
        files_widget = self.crane_parameters.ui.lw_crane_files
        file_paths = [
            str(files_widget.item(index).data(Qt.ItemDataRole.UserRole))
            for index in range(files_widget.count())
            if files_widget.item(index).data(Qt.ItemDataRole.UserRole)
        ]

        try:
            self.current_crane_id = self.database.save_crane(
                name=name,
                form_data=form_data,
                file_paths=file_paths,
                crane_id=None if as_new else self.current_crane_id,
                workshop_id=self.current_workshop_id,
            )
        except Exception as error:
            QMessageBox.critical(self, "Ошибка базы данных", f"Не удалось сохранить кран:\n{error}")
            return

        self.ui.lb_this_crane_id.setText(f"ID крана: {self.current_crane_id}")
        self.ui.statusbar.showMessage(f"Кран «{name}» сохранён в базе данных.")

    def open_workshop_window(self):
        window = WorkshopWindow(
            self.database,
            self.current_workshop_id,
            self,
        )
        window.workshop_selected.connect(self.select_workshop)
        window.exec()

    def select_workshop(self, workshop: dict):
        """Связывает редактируемый кран с цехом и подставляет его условия."""
        if self.current_workshop_id is not None and self.current_workshop_id != workshop["id"]:
            old_span = self.crane_parameters.ui.dsb_span.value()
            new_span = workshop.get("span")
            old_rail = self.shop_environment.ui.cb_crane_way_rail.currentData()
            new_rail = workshop.get("crane_way_rail")
            changes = []
            if new_span is None or abs(old_span - float(new_span)) > 1e-6:
                old_text = f"{old_span:g} м" if old_span else "не задан"
                new_text = f"{float(new_span):g} м" if new_span is not None else "не задан"
                changes.append(f"пролёт: {old_text} → {new_text}")
            if old_rail != new_rail:
                changes.append(f"рельс: {old_rail or 'не задан'} → {new_rail or 'не задан'}")
            if changes:
                QMessageBox.warning(
                    self,
                    "Параметры цеха изменятся",
                    "При переназначении цеха параметры крана будут заменены:\n\n"
                    + "\n".join(changes),
                )
        self.current_workshop_id = workshop["id"]
        self.shop_environment.apply_data(workshop)
        if workshop.get("span") is not None:
            self.crane_parameters.ui.dsb_span.setValue(float(workshop["span"]))
        self.shop_environment.setEnabled(False)
        self.crane_parameters.ui.dsb_span.setEnabled(False)
        self.ui.lb_selected_workshop.setText(f"Цех: {workshop['name']} (ID {workshop['id']})")
        self.ui.statusbar.showMessage(f"Для крана выбран цех «{workshop['name']}».")

    def create_new_crane(self):
        """Очищает форму для новой конфигурации, не меняя сохранённые записи."""
        base = self.crane_parameters.ui
        base.cb_has_aux_hoist.setChecked(False)
        base.pb_x60.setChecked(False)
        for widget in (
            base.dsb_cap, base.dsb_aux_cap, base.dsb_span, base.dsb_height,
            base.dsb_aux_height, base.dsb_hoist_speed, base.dsb_aux_hoist_speed,
            base.dsb_bridge_speed, base.dsb_trolley_speed,
        ):
            widget.setValue(0)
        for widget in (base.sb_mod, base.sb_cap_mode, base.sb_aux_mod, base.sb_bridge_mod, base.sb_trolley_mod):
            widget.setValue(1)
        base.lw_crane_files.clear()

        shop = self.shop_environment.ui
        shop.cb_climate.setCurrentIndex(0)
        shop.sb_climate.setValue(shop.sb_climate.minimum())
        shop.sl_temp_min.setValue(0)
        shop.sl_temp_max.setValue(0)
        shop.sb_crane_way_length.setValue(0)
        shop.cb_crane_way_rail.setCurrentIndex(0)
        shop.dsb_span.setValue(0)
        shop.cb_current.setCurrentIndex(0)
        shop.cb_crane_feeding.setCurrentIndex(0)

        self.additional_parameters.apply_data({})
        self.crane_standards.apply_data({})
        self.current_crane_id = None
        self.current_workshop_id = None
        self.validated_data = None
        self.ui.le_this_crane_name.clear()
        self.ui.lb_this_crane_id.setText("ID крана: ещё не сохранён")
        self.ui.lb_selected_workshop.setText("Цех: не выбран")
        self.shop_environment.setEnabled(False)
        self.crane_parameters.ui.dsb_span.setEnabled(False)
        self.input_data = self.collect_input_data()
        self.ui.tb_input_summary.clear()
        self.ui.statusbar.showMessage("Форма очищена. Заполните данные нового крана.")

    def open_database_window(self):
        window = DatabaseWindow(self.database, self)
        window.crane_selected.connect(self.load_crane_from_database)
        window.exec()

    def load_crane_from_database(self, crane_id: int):
        """Загружает выбранную запись обратно во все страницы формы."""
        try:
            record = self.database.get_crane(crane_id)
        except Exception as error:
            QMessageBox.critical(self, "Ошибка базы данных", f"Не удалось загрузить кран:\n{error}")
            return
        if record is None:
            QMessageBox.warning(self, "Кран не найден", f"Запись с ID {crane_id} не найдена.")
            return

        data = record["data"]
        state = data.get("_form_state", {})
        self.validated_data = None
        self.shop_environment.apply_data(data, state)
        self.crane_parameters.apply_data(data, state)
        self.additional_parameters.apply_data(data)
        self.crane_standards.apply_data(data)
        self.crane_parameters.ui.lw_crane_files.set_files(data.get("_file_paths", []))

        self.current_crane_id = record["id"]
        self.current_workshop_id = record["workshop_id"]
        if record["workshop"]:
            self.ui.lb_selected_workshop.setText(
                f"Цех: {record['workshop']['name']} (ID {self.current_workshop_id})"
            )
            self.shop_environment.setEnabled(False)
            self.crane_parameters.ui.dsb_span.setEnabled(False)
        else:
            self.ui.lb_selected_workshop.setText("Цех: не выбран")
            self.shop_environment.setEnabled(False)
            self.crane_parameters.ui.dsb_span.setEnabled(False)
        self.ui.le_this_crane_name.setText(record["name"])
        self.ui.lb_this_crane_id.setText(f"ID крана: {self.current_crane_id}")
        self.input_data = self.collect_input_data()
        self.ui.tb_input_summary.setHtml(self._build_summary_html(self.input_data))
        self.ui.statusbar.showMessage(f"Загружен кран «{record['name']}» (ID {self.current_crane_id}).")
        self.show()
        self.raise_()
        self.activateWindow()

    @staticmethod
    def _load_input_descriptions() -> dict:
        path = Path(__file__).with_name("input_description.txt")
        text = path.read_text(encoding="utf-8")
        marker = "input_data_description ="
        return ast.literal_eval(text.split(marker, 1)[1].strip())

    @staticmethod
    def _json_default(value):
        if hasattr(value, "item"):
            return value.item()
        return str(value)

    def _build_summary_html(self, data: dict) -> str:
        descriptions = self._load_input_descriptions()
        rows = []
        for key, value in data.items():
            description = escape(descriptions.get(key, key))
            if value is None:
                rendered = "<i>не задано</i>"
            elif isinstance(value, dict):
                rendered = escape(str(value.get("name", "")))
            elif key == "mod":
                rendered = escape(f"A{value}")
            elif key.endswith("_mod"):
                rendered = escape(f"M{value}")
            elif key.endswith("speed"):
                rendered = escape(f"{float(value):.2f}")
            else:
                rendered = escape(str(value))
            rows.append(f"<tr><td>{description}</td><td><b>{rendered}</b></td></tr>")

        json_data = {
            key: value.get("name") if isinstance(value, dict) and "name" in value else value
            for key, value in data.items()
        }
        json_text = json.dumps(
            json_data,
            ensure_ascii=False,
            indent=2,
            default=self._json_default,
        )
        return (
            "<style>body{font-family:Segoe UI, sans-serif} table{border-collapse:collapse;width:100%}"
            "td{border-bottom:1px solid #ddd;padding:4px 8px;vertical-align:top}"
            "td:first-child{width:55%} pre{white-space:pre-wrap;background:#f4f6f8;padding:10px}</style>"
            "<h2>Проверенные исходные параметры</h2>"
            "<table>" + "".join(rows) + "</table>"
            "<h2>JSON</h2><pre>" + escape(json_text) + "</pre>"
        )
