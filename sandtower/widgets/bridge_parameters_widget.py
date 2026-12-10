"""Форма параметров моста крана."""

from PySide6.QtCore import QEvent, Qt, Signal
from PySide6.QtWidgets import (
    QApplication,
    QGroupBox,
    QStyle,
    QStyleOptionGroupBox,
    QWidget,
)

from ..forms.ui_bridge_parameters_form import Ui_BridgeParametersForm


class BridgeParametersWidget(QWidget):
    defaults_requested = Signal()
    data_changed = Signal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_BridgeParametersForm()
        self.ui.setupUi(self)

        self.ui.dsb_crane_span.valueChanged.connect(self._emit_data_changed)
        self.ui.sb_bridge_wheel_count.valueChanged.connect(self._emit_data_changed)
        self.ui.dsb_bridge_wheel_diameter.valueChanged.connect(self._emit_data_changed)

        self.ui.gb_bridge_parameters.installEventFilter(self)
        self.ui.gb_bridge_parameters.setMouseTracking(True)

    def get_data(self) -> dict:
        return {
            "span": self.ui.dsb_crane_span.value(),
            "qnt_bridge_wheel": self.ui.sb_bridge_wheel_count.value(),
            "bridge_wheel_diameter": self.ui.dsb_bridge_wheel_diameter.value(),
        }

    def apply_defaults(self, result_data: dict):
        """Подставляет поддерживаемые crane значения по умолчанию."""
        wheel_count = result_data.get("qnt_bridge_wheel")
        if wheel_count is not None:
            self.ui.sb_bridge_wheel_count.setValue(int(wheel_count))

    @staticmethod
    def _title_rect(group_box: QGroupBox):
        option = QStyleOptionGroupBox()
        group_box.initStyleOption(option)
        return group_box.style().subControlRect(
            QStyle.ComplexControl.CC_GroupBox,
            option,
            QStyle.SubControl.SC_GroupBoxLabel,
            group_box,
        )

    def eventFilter(self, watched, event):
        if watched is self.ui.gb_bridge_parameters:
            if event.type() == QEvent.Type.MouseMove:
                if self._title_rect(watched).contains(event.position().toPoint()):
                    watched.setCursor(Qt.CursorShape.PointingHandCursor)
                else:
                    watched.unsetCursor()
            elif (
                event.type() == QEvent.Type.MouseButtonDblClick
                and event.button() == Qt.MouseButton.LeftButton
                and self._title_rect(watched).contains(event.position().toPoint())
            ):
                self.defaults_requested.emit()
                return True
        return super().eventFilter(watched, event)

    def _emit_data_changed(self, *_):
        self.data_changed.emit(self.get_data())


if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)
    window = BridgeParametersWidget()
    window.show()
    sys.exit(app.exec())
