
import sys
from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget, QMessageBox, QApplication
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

        # Делаем кнопку pb_x60 кнопкой-переключателем (залипающей)
        self.ui.pb_x60.setCheckable(True)
        self.ui.pb_x60.toggled.connect(self.on_x60_toggled)
        # Подключаем кнопки и загрузку сохранённых файлов
        self.ui.pb_add_files.clicked.connect(self.ui.lw_crane_files.add_files_via_dialog)
        self.ui.pb_remove_file.clicked.connect(self.ui.lw_crane_files.remove_selected_file)
        self.ui.lw_crane_files.set_storage_folder("data/crane_files")


    def on_x60_toggled(self, checked: bool):
        factor = 60.0 if checked else (1.0 / 60.0)

        for box in self.speed_boxes:
            # Блокируем сигналы на время пересчёта, чтобы не дёргать лишние события
            box.blockSignals(True)
            box.setValue(round(box.value() * factor, 4))
            box.blockSignals(False)

        # Меняем подпись кнопки и заголовка блока для наглядности (по желанию)
        if checked:
            self.ui.pb_x60.setText("all / 60")
        else:
            self.ui.pb_x60.setText("all x 60")



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BaseCraneParametersWidget()
    window.show()
    sys.exit(app.exec())