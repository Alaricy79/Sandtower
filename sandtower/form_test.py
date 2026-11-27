import importlib.util
import inspect
import os
import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QTabWidget, QWidget, QMessageBox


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
        # Ищем только сгенерированные файлы вида ui_*.py
        if filename.startswith("ui_") and filename.endswith(".py"):
            filepath = os.path.join(folder_path, filename)
            module_name = filename[:-3]

            try:
                # Динамически загружаем .py файл как модуль
                spec = importlib.util.spec_from_file_location(module_name, filepath)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)

                # Ищем внутри модуля класс, имя которого начинается с "Ui_"
                for name, obj in inspect.getmembers(module, inspect.isclass):
                    if name.startswith("Ui_"):
                        found_uis.append((filename, obj))
                        print(f"[OK] Загружен {name} из {filename}")

            except Exception as e:
                print(f"[ОШИБКА] Не удалось загрузить {filename}: {e}")

    return found_uis


class FormPreviewWindow(QMainWindow):
    def __init__(self, forms_dir: str):
        super().__init__()
        self.setWindowTitle("Предпросмотр всех UI-форм (forms/)")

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

        # Для каждой найденной формы создаем вкладку и «натягиваем» интерфейс
        for filename, ui_class in ui_list:
            container = QWidget()
            ui = ui_class()
            ui.setupUi(container)
            self.tabs.addTab(container, filename)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Определяем путь к папке forms относительно этого скрипта
    base_dir = os.path.dirname(os.path.abspath(__file__))
    forms_folder = os.path.join(base_dir, "forms")

    window = FormPreviewWindow(forms_folder)
    window.show()
    sys.exit(app.exec())
