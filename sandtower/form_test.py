import importlib.util
import inspect
import os
import sys
from pathlib import Path

# 1. Добавляем корневую папку проекта в sys.path (исправляет No module named 'sandtower')
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QTabWidget, QWidget,
    QMessageBox, QDialog, QLabel, QVBoxLayout
)


def load_ui_classes_from_folder(folder_path: str) -> list[tuple[str, type]]:
    """
    Сканирует папку forms/, находит все файлы ui_*.py 
    и возвращает список кортежей (имя_файла, класс_Ui).
    """
    found_uis = []

    if not os.path.isdir(folder_path):
        print(f"Папка не найдена: {folder_path}")
        return found_uis

    for filename in sorted(os.listdir(folder_path)):
        if filename.startswith("ui_") and filename.endswith(".py"):
            filepath = os.path.join(folder_path, filename)
            module_name = filename[:-3]

            try:
                spec = importlib.util.spec_from_file_location(module_name, filepath)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)

                for name, obj in inspect.getmembers(module, inspect.isclass):
                    if name.startswith("Ui_"):
                        found_uis.append((filename, obj))
                        print(f"[OK] Загружен {name} из {filename}")

            except Exception as e:
                print(f"[ОШИБКА] Не удалось загрузить {filename}: {e}")

    return found_uis


def create_matching_container(ui_class: type) -> QWidget:
    """Подбирает подходящий базовый контейнер (QMainWindow / QDialog / QWidget) для setupUi."""
    try:
        src = inspect.getsource(ui_class.setupUi)
    except (OSError, TypeError):
        src = ""

    if ui_class.__name__ == "Ui_MainWindow" or "setCentralWidget" in src:
        return QMainWindow()
    if ui_class.__name__ == "Ui_Dialog":
        return QDialog()
    return QWidget()


class FormPreviewWindow(QMainWindow):
    def __init__(self, forms_dir: str):
        super().__init__()
        self.setWindowTitle("Предпросмотр всех UI-форм (forms/)")
        self.resize(1000, 700)

        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        ui_list = load_ui_classes_from_folder(forms_dir)

        if not ui_list:
            QMessageBox.warning(
                self,
                "Формы не найдены",
                f"В папке '{forms_dir}' не найдено ни одного файла ui_*.py.\n"
                "Сначала сконвертируйте .ui файлы через pyside6-uic."
            )
            return

        # Для каждой найденной формы создаём вкладку с подходящим контейнером
        for filename, ui_class in ui_list:
            try:
                container = create_matching_container(ui_class)
                ui = ui_class()
                ui.setupUi(container)
                self.tabs.addTab(container, filename)
            except Exception as e:
                # Если конкретная форма упала — выводим ошибку на её вкладке, не роняя программу
                err_widget = QWidget()
                err_layout = QVBoxLayout(err_widget)
                err_layout.addWidget(QLabel(f"Ошибка инициализации {filename}:\n{e}"))
                self.tabs.addTab(err_widget, f"[ERR] {filename}")
                print(f"[ОШИБКА] Ошибка setupUi для {filename}: {e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    base_dir = os.path.dirname(os.path.abspath(__file__))
    forms_folder = os.path.join(base_dir, "forms")

    window = FormPreviewWindow(forms_folder)
    window.show()
    sys.exit(app.exec())
