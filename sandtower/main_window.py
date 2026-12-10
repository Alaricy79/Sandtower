"""Главное окно приложения Sandtower."""

from PySide6.QtWidgets import QMainWindow, QTabWidget

from .widgets.base_crane_parameters_widget import BaseCraneParametersWidget
from .widgets.shop_env_widget import ShopEnvWidget


class MainWindow(QMainWindow):
    """Объединяет формы характеристик крана и условий эксплуатации."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Sandtower — проектирование крана")
        self.resize(1100, 720)

        self.tabs = QTabWidget(self)
        self.setCentralWidget(self.tabs)

        self.crane_parameters = BaseCraneParametersWidget(self)
        self.shop_environment = ShopEnvWidget(self)

        self.tabs.addTab(self.crane_parameters, "Параметры крана")
        self.tabs.addTab(self.shop_environment, "Условия эксплуатации")
