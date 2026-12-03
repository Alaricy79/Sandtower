import sys
from PySide6.QtCore import Signal, QEvent, Qt
from PySide6.QtWidgets import (
    QWidget,
    QMessageBox,
    QApplication,
    QGroupBox,
    QStyle,
    QStyleOptionGroupBox,
)
from forms.ui_base_crane_parameters_form import Ui_base_crane_parameters_form


class BaseCraneParametersWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_base_crane_parameters_form()
        self.ui.setupUi(self)

        self.speed_boxes = [
            self.ui.dsb_cap_speed,
            self.ui.dsb_aux_speed,
            self.ui.dsb_bridge_speed,
            self.ui.dsb_trolley_speed,
        ]
        for box in self.speed_boxes:
            box.setMaximum(300.0)

        # Режимы механизмов
        self.machinery_mode_boxes = [
            self.ui.sb_cap_mode,
            self.ui.sb_aux_mode,
            self.ui.sb_bridge_mode,
            self.ui.sb_troley_mode,
        ]
        self.ui.sb_crane_mode.valueChanged.connect(self.on_crane_mode_changed)

        # Виджеты и подписи вспомогательного подъёма
        self.aux_widgets = [
            self.ui.dsb_aux_cap,
            self.ui.sb_aux_mode,
            self.ui.lb_aux_mode,
            self.ui.dsb_aux_speed,
            self.ui.lb_aux_speed,
            self.ui.dsb_aux_height,
            self.ui.lb_aux_height,
        ]

        # Блокировка/разблокировка полей вспомогательного подъёма по чекбоксу
        self.ui.cb_aux_hoist.toggled.connect(self.on_aux_hoist_toggled)
        self.on_aux_hoist_toggled(self.ui.cb_aux_hoist.isChecked())

        # Делаем кнопку pb_x60 кнопкой-переключателем (залипающей)
        self.ui.pb_x60.setCheckable(True)
        self.ui.pb_x60.toggled.connect(self.on_x60_toggled)

        # Подключаем кнопки и загрузку сохранённых файлов
        self.ui.pb_add_files.clicked.connect(self.ui.lw_crane_files.add_files_via_dialog)
        self.ui.pb_remove_file.clicked.connect(self.ui.lw_crane_files.remove_selected_file)
        self.ui.lw_crane_files.set_storage_folder("data/crane_files")

        # Привязываем двойной клик по заголовкам QGroupBox к обработчикам
        self.groupbox_dblclick_handlers = {
            self.ui.gb_capacity: self.on_capacity_title_dblclicked,
            self.ui.gb_modes: self.on_modes_title_dblclicked,
            self.ui.gb_speeds: self.on_speeds_title_dblclicked,
            self.ui.gb_span: self.on_span_title_dblclicked,
            self.ui.gb_heights: self.on_heights_title_dblclicked,
        }
        for group_box in self.groupbox_dblclick_handlers:
            group_box.installEventFilter(self)
            group_box.setMouseTracking(True)

    # --- Фильтр событий для заголовков QGroupBox ---

    def _is_groupbox_title_hovered(self, group_box: QGroupBox, pos) -> bool:
        """Проверяет, находятся ли координаты курсора внутри области заголовка QGroupBox."""
        opt = QStyleOptionGroupBox()
        group_box.initStyleOption(opt)
        title_rect = group_box.style().subControlRect(
            QStyle.ComplexControl.CC_GroupBox,
            opt,
            QStyle.SubControl.SC_GroupBoxLabel,
            group_box,
        )
        return title_rect.contains(pos)

    def eventFilter(self, watched, event):
        if watched in self.groupbox_dblclick_handlers:
            if event.type() == QEvent.Type.MouseMove:
                if self._is_groupbox_title_hovered(watched, event.position().toPoint()):
                    watched.setCursor(Qt.CursorShape.PointingHandCursor)
                else:
                    watched.unsetCursor()

            elif event.type() == QEvent.Type.MouseButtonDblClick:
                if (
                    event.button() == Qt.MouseButton.LeftButton
                    and self._is_groupbox_title_hovered(watched, event.position().toPoint())
                ):
                    handler = self.groupbox_dblclick_handlers[watched]
                    handler()
                    return True

        return super().eventFilter(watched, event)

    # --- Заглушки двойного клика по заголовкам (для будущих значений по умолчанию) ---

    def on_capacity_title_dblclicked(self):
        print("нажат обработчик дабл клик для грузоподъемности")

    def on_modes_title_dblclicked(self):
        print("нажат обработчик дабл клик для режимов")

    def on_speeds_title_dblclicked(self):
        print("нажат обработчик дабл клик для скорости")

    def on_span_title_dblclicked(self):
        print("нажат обработчик дабл клик для пролета")

    def on_heights_title_dblclicked(self):
        print("нажат обработчик дабл клик для высот подъема")

    # --- Остальные обработчики формы ---

    def on_crane_mode_changed(self, value: int):
        for box in self.machinery_mode_boxes:
            box.blockSignals(True)
            box.setValue(value)
            box.blockSignals(False)

    def on_aux_hoist_toggled(self, checked: bool):
        for widget in self.aux_widgets:
            widget.setEnabled(checked)

        if checked:
            self.ui.sb_aux_mode.blockSignals(True)
            self.ui.sb_aux_mode.setValue(self.ui.sb_crane_mode.value())
            self.ui.sb_aux_mode.blockSignals(False)

    def on_x60_toggled(self, checked: bool):
        factor = 60.0 if checked else (1.0 / 60.0)

        for box in self.speed_boxes:
            if not box.isEnabled():
                continue
            box.blockSignals(True)
            box.setValue(round(box.value() * factor, 4))
            box.blockSignals(False)

        if checked:
            self.ui.pb_x60.setText("all / 60")
        else:
            self.ui.pb_x60.setText("all x 60")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BaseCraneParametersWidget()
    window.show()
    sys.exit(app.exec())
