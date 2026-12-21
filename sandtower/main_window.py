"""Главное окно с четырьмя страницами исходных данных."""

import ast
import json
from html import escape
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFileDialog, QGroupBox, QMainWindow, QMessageBox
from crane import crane

from .forms.ui_main_window import Ui_MainWindow
from .database import (
    CustomerWindow,
    DatabaseManager,
    DatabaseWindow,
    TenderWindow,
    WorkshopWindow,
)
from .pdf_report import create_crane_pdf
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
        self.current_tender_id = None
        self.current_customer_id = None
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
        self.ui.cb_customers_names.setEnabled(False)
        self.ui.cb_crane_workshop.setEnabled(False)
        self._refresh_customer_combo()
        self._refresh_tender_combo()
        self.ui.pb_fill_defaults.clicked.connect(self.fill_all_defaults)
        self.ui.pb_save_to_database.clicked.connect(self.save_crane_to_database)
        self.ui.pb_create_new_crane.clicked.connect(self.create_new_crane)
        self.ui.pb_save_as_new_crane.clicked.connect(
            lambda: self.save_crane_to_database(as_new=True)
        )
        self.ui.pb_open_database.clicked.connect(self.open_database_window)
        self.ui.pb_create_pdf.clicked.connect(self.create_crane_pdf)
        self.ui.pb_select_workshop.clicked.connect(self.open_workshop_window)
        self.ui.pb_create_customer.clicked.connect(self.open_customer_window)
        self.ui.pb_open_customers.clicked.connect(self.open_customers_database)
        self.ui.pb_create_tender.clicked.connect(self.open_tender_window)
        self.ui.cb_tender_id.currentIndexChanged.connect(self._tender_combo_changed)
        self.ui.cb_crane_workshop.currentIndexChanged.connect(self._workshop_combo_changed)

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
        """Формирует имя (если не задано), проверяет параметры и обновляет сводку."""
        if not self.ui.le_this_crane_name.text().strip():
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
        if self.current_tender_id is None or self.current_workshop_id is None:
            QMessageBox.warning(
                self,
                "Не выбран тендер или цех",
                "Выберите тендер и один из его цехов перед сохранением крана.",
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
                tender_id=self.current_tender_id,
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

    def select_workshop(self, workshop: dict, from_tender: bool = False):
        """Подставляет цех и проверяет его принадлежность выбранному тендеру."""
        if self.current_tender_id is not None:
            tender = self.database.get_tender(self.current_tender_id)
            if tender and workshop["id"] not in tender["workshop_ids"]:
                QMessageBox.warning(
                    self,
                    "Цех не входит в тендер",
                    "Выберите цех из выпадающего списка цехов этого тендера.",
                )
                return
            from_tender = True
        if not from_tender and self.current_tender_id is not None:
            self.current_tender_id = None
            self._refresh_tender_combo()
        if not from_tender:
            if (
                self.current_customer_id is not None
                and self.current_customer_id not in workshop.get("customer_ids", [])
            ):
                self.current_customer_id = None
                self._refresh_customer_combo()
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
        tender = self.database.get_tender(self.current_tender_id) if self.current_tender_id else None
        self._set_workshop_options(
            tender.get("workshops", []) if tender else [workshop],
            selected_id=workshop["id"],
        )
        self.ui.statusbar.showMessage(f"Для крана выбран цех «{workshop['name']}».")

    def open_customer_window(self):
        window = CustomerWindow(self.database, self)
        window.customer_selected.connect(self.select_customer)
        window.exec()

    def open_customers_database(self):
        CustomerWindow(self.database, self, management_only=True).exec()

    def select_customer(self, customer: dict):
        if self.current_tender_id is not None and self.current_customer_id != customer["id"]:
            self.current_tender_id = None
            self._refresh_tender_combo()
        self.current_customer_id = customer["id"]
        self._refresh_customer_combo()
        if (
            self.current_workshop_id is not None
            and self.current_workshop_id not in customer.get("workshop_ids", [])
        ):
            self._clear_workshop_selection()
        self.ui.statusbar.showMessage(f"Выбран заказчик «{customer['name']}».")

    def open_tender_window(self):
        window = TenderWindow(
            self.database,
            self,
            default_customer_id=self.current_customer_id,
            default_workshop_ids=[self.current_workshop_id] if self.current_workshop_id else [],
        )
        window.tender_selected.connect(self.select_tender)
        window.exec()

    def select_tender(self, tender: dict):
        """Привязывает кран к тендеру и показывает его список цехов."""
        if "workshops" not in tender:
            tender = self.database.get_tender(tender["id"]) or tender
        self.current_tender_id = tender["id"]
        self.current_customer_id = tender["customer_id"]
        self._refresh_customer_combo()
        self._refresh_tender_combo()
        workshops = tender.get("workshops", [])
        workshop_ids = tender.get("workshop_ids", [])
        if not workshops:
            workshops = [
                workshop for workshop_id in workshop_ids
                if (workshop := self.database.get_workshop(workshop_id))
            ]
        preferred_id = self.current_workshop_id if self.current_workshop_id in workshop_ids else None
        if len(workshops) == 1:
            self.select_workshop(workshops[0], from_tender=True)
        elif preferred_id is not None:
            selected = next((item for item in workshops if item["id"] == preferred_id), None)
            if selected:
                self.select_workshop(selected, from_tender=True)
        else:
            self._clear_workshop_selection()
            self._set_workshop_options(workshops)
            self.ui.statusbar.showMessage(
                f"Выберите цех для крана из тендера «{tender['name']}»."
            )
            return
        self.ui.statusbar.showMessage(
            f"Кран будет добавлен в тендер «{tender['name']}»; заказчик и цех заполнены из тендера."
        )

    def _set_workshop_options(self, workshops: list[dict], selected_id: int | None = None):
        combo = self.ui.cb_crane_workshop
        previous = combo.blockSignals(True)
        combo.clear()
        combo.addItem("— выберите цех —", None)
        selected_index = 0
        for workshop in workshops:
            combo.addItem(workshop["name"], workshop["id"])
            if workshop["id"] == selected_id:
                selected_index = combo.count() - 1
        combo.setCurrentIndex(selected_index)
        combo.setEnabled(self.current_tender_id is not None and len(workshops) > 1)
        combo.blockSignals(previous)

    def _workshop_combo_changed(self, index: int):
        workshop_id = self.ui.cb_crane_workshop.itemData(index)
        if workshop_id is None:
            self._clear_workshop_selection()
            return
        workshop = self.database.get_workshop(int(workshop_id))
        if workshop:
            self.select_workshop(workshop, from_tender=self.current_tender_id is not None)

    def _refresh_customer_combo(self):
        combo = self.ui.cb_customers_names
        previous = combo.blockSignals(True)
        combo.clear()
        combo.addItem("— заказчик —", None)
        if self.current_customer_id is not None:
            customer = self.database.get_customer(self.current_customer_id)
            if customer:
                combo.addItem(customer["name"], customer["id"])
                combo.setCurrentIndex(1)
            else:
                self.current_customer_id = None
        combo.blockSignals(previous)

    def _refresh_tender_combo(self):
        combo = self.ui.cb_tender_id
        previous = combo.blockSignals(True)
        combo.clear()
        combo.addItem("— выбрать тендер —", None)
        selected_index = 0
        for tender in self.database.search_tenders():
            combo.addItem(f"{tender['name']} (ID {tender['id']})", tender["id"])
            if tender["id"] == self.current_tender_id:
                selected_index = combo.count() - 1
        combo.setCurrentIndex(selected_index)
        combo.blockSignals(previous)

    def _tender_combo_changed(self, index: int):
        tender_id = self.ui.cb_tender_id.itemData(index)
        if tender_id is None:
            self.current_tender_id = None
            self.current_customer_id = None
            self._refresh_customer_combo()
            self._clear_workshop_selection()
            self._set_workshop_options([])
            return
        tender = self.database.get_tender(int(tender_id))
        if tender:
            self.select_tender(tender)

    def _clear_workshop_selection(self):
        self.current_workshop_id = None
        combo = self.ui.cb_crane_workshop
        previous = combo.blockSignals(True)
        if combo.count():
            combo.setCurrentIndex(0)
        combo.blockSignals(previous)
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
        self.crane_parameters.ui.dsb_span.setValue(0)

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
        self.current_tender_id = None
        self.current_customer_id = None
        self.validated_data = None
        self.ui.le_this_crane_name.clear()
        self.ui.lb_this_crane_id.setText("ID крана: ещё не сохранён")
        self._set_workshop_options([])
        self._refresh_customer_combo()
        self._refresh_tender_combo()
        self.shop_environment.setEnabled(False)
        self.crane_parameters.ui.dsb_span.setEnabled(False)
        self.input_data = self.collect_input_data()
        self.ui.tb_input_summary.clear()
        self.ui.statusbar.showMessage("Форма очищена. Заполните данные нового крана.")

    def open_database_window(self):
        window = DatabaseWindow(self.database, self)
        window.crane_selected.connect(self.load_crane_from_database)
        window.exec()

    def create_crane_pdf(self):
        """Проверяет текущую конфигурацию и сохраняет её карточку в PDF."""
        input_data = self.collect_input_data()
        try:
            processor = self._process_crane_data(input_data)
        except Exception as error:
            QMessageBox.warning(
                self,
                "Нельзя создать PDF",
                f"Crane не принял введённые параметры:\n{error}",
            )
            return

        report_data = {
            key: processor.result_data.get(key, value)
            for key, value in input_data.items()
        }
        crane_name = self.ui.le_this_crane_name.text().strip() or self._generate_crane_name()
        suggested_name = f"Кран_{self.current_crane_id or 'новый'}_{crane_name}.pdf"
        for character in '<>:/\\|?*"':
            suggested_name = suggested_name.replace(character, "_")
        path, _ = QFileDialog.getSaveFileName(
            self,
            "Сохранить карточку крана в PDF",
            suggested_name,
            "PDF-файлы (*.pdf)",
        )
        if not path:
            return
        if not path.lower().endswith(".pdf"):
            path += ".pdf"

        customer = self.database.get_customer(self.current_customer_id) if self.current_customer_id else None
        tender = self.database.get_tender(self.current_tender_id) if self.current_tender_id else None
        workshop = self.database.get_workshop(self.current_workshop_id) if self.current_workshop_id else None
        labels = self._load_input_descriptions()
        labels.update({
            "climate": "Климатическое исполнение",
            "temp_min": "Минимальная температура в цехе",
            "temp_max": "Максимальная температура в цехе",
            "crane_way_length": "Длина кранового пути",
            "crane_way_rail": "Рельс кранового пути",
            "current": "Электропитание крана",
            "feeding": "Тип токоподвода",
            "cap_mode": "Режим главного подъёма",
        })
        for key, value in list(labels.items()):
            labels[key] = value.rstrip(" *").strip().capitalize()

        shop_keys = tuple(self.shop_environment.get_data())
        base_keys = tuple(self.crane_parameters.get_data())
        additional_keys = tuple(self.additional_parameters.get_data())
        standard_keys = tuple(self.crane_standards.get_data())
        sections = [
            ("Параметры цеха", {key: report_data.get(key) for key in shop_keys}),
            ("Базовые параметры крана", {key: report_data.get(key) for key in base_keys}),
            ("Параметры компонентов", {key: report_data.get(key) for key in additional_keys}),
            ("Стандарты компонентов", {key: report_data.get(key) for key in standard_keys}),
        ]
        files_widget = self.crane_parameters.ui.lw_crane_files
        attachments = [
            str(files_widget.item(index).data(Qt.ItemDataRole.UserRole))
            for index in range(files_widget.count())
            if files_widget.item(index).data(Qt.ItemDataRole.UserRole)
        ]
        speed_unit = "м/с" if self.crane_parameters.ui.pb_x60.isChecked() else "м/мин"
        if speed_unit == "м/с":
            for key in ("hoist_speed", "aux_hoist_speed", "bridge_speed", "trolley_speed"):
                value = report_data.get(key)
                if value is not None:
                    report_data[key] = float(value) / 60
            sections = [
                (title, {key: report_data.get(key) for key in values})
                for title, values in sections
            ]
        try:
            create_crane_pdf(
                path,
                crane_name=crane_name,
                crane_id=self.current_crane_id,
                customer=customer,
                tender=tender,
                workshop=workshop,
                sections=sections,
                labels=labels,
                attachments=attachments,
                has_aux_hoist=self.crane_parameters.ui.cb_has_aux_hoist.isChecked(),
                speed_unit=speed_unit,
            )
        except Exception as error:
            QMessageBox.critical(self, "Ошибка создания PDF", f"Не удалось создать файл:\n{error}")
            return
        self.ui.statusbar.showMessage(f"PDF крана сохранён: {path}")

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
        self.current_tender_id = record["tender_id"]
        self.current_customer_id = record["customer"]["id"] if record["customer"] else None
        self._refresh_customer_combo()
        self._refresh_tender_combo()
        if record["workshop"]:
            tender = record["tender"]
            options = tender["workshops"] if tender else [record["workshop"]]
            selected = next(
                (workshop for workshop in options if workshop["id"] == self.current_workshop_id),
                None,
            )
            if selected is not None:
                self.select_workshop(selected, from_tender=True)
            elif len(options) == 1:
                self.select_workshop(options[0], from_tender=True)
            else:
                self._clear_workshop_selection()
                self._set_workshop_options(options)
        else:
            self.shop_environment.setEnabled(False)
            self.crane_parameters.ui.dsb_span.setEnabled(False)
            self._clear_workshop_selection()
            self._set_workshop_options(record["tender"]["workshops"] if record["tender"] else [])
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
