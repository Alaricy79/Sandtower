
import sys
from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget, QMessageBox, QApplication
from forms.ui_base_crane_parameters_form import Ui_base_crane_parameters_form


class BaseCraneParameters(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_base_crane_parameters_form()
        self.ui.setupUi(self)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BaseCraneParameters()
    window.show()
    sys.exit(app.exec())