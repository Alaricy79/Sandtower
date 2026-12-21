import os
import sys
import subprocess
from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QFileDialog, QTextEdit, QLabel, QMessageBox
)


class UiConverterWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Конвертер .ui → .py (pyside6-uic)")
        self.resize(620, 320)
        self.setAcceptDrops(True)  # Разрешаем перетаскивание файла в окно

        # Центральный виджет и главный layout
        central = QWidget()
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(14, 14, 14, 14)
        main_layout.setSpacing(10)
        self.setCentralWidget(central)

        # Строка выбора входного файла
        main_layout.addWidget(QLabel("Исходный файл интерфейса (.ui):"))
        file_row = QHBoxLayout()
        self.ui_path_edit = QLineEdit()
        self.ui_path_edit.setPlaceholderText("Выберите файл через «Обзор...» или перетащите .ui сюда")
        self.ui_path_edit.textChanged.connect(self.update_output_preview)

        browse_btn = QPushButton("Обзор...")
        browse_btn.clicked.connect(self.browse_ui_file)

        file_row.addWidget(self.ui_path_edit, stretch=1)
        file_row.addWidget(browse_btn)
        main_layout.addLayout(file_row)

        # Предпросмотр пути выходного файла
        self.out_label = QLabel("Выходной файл: —")
        self.out_label.setStyleSheet("color: #475569;")
        main_layout.addWidget(self.out_label)

        # Кнопка запуска конвертации
        btn_row = QHBoxLayout()
        btn_row.addStretch()
        self.convert_btn = QPushButton("Конвертировать")
        self.convert_btn.setMinimumHeight(34)
        self.convert_btn.setMinimumWidth(160)
        self.convert_btn.setEnabled(False)
        self.convert_btn.clicked.connect(self.convert_file)
        btn_row.addWidget(self.convert_btn)
        main_layout.addLayout(btn_row)

        # Поле лога выполнения
        main_layout.addWidget(QLabel("Журнал выполнения:"))
        self.log_edit = QTextEdit()
        self.log_edit.setReadOnly(True)
        main_layout.addWidget(self.log_edit, stretch=1)

    def browse_ui_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите файл Qt Designer",
            "",
            "Qt Designer UI (*.ui);;Все файлы (*.*)"
        )
        if file_path:
            self.ui_path_edit.setText(file_path)

    def get_output_path(self, ui_path_str: str) -> Path | None:
        p = Path(ui_path_str.strip())
        if not ui_path_str.strip():
            return None
        return p.with_name(f"ui_{p.stem}.py")

    def update_output_preview(self, text: str):
        out_path = self.get_output_path(text)
        if out_path and text.strip().lower().endswith(".ui"):
            self.out_label.setText(f"Выходной файл: {out_path}")
            self.convert_btn.setEnabled(True)
        else:
            self.out_label.setText("Выходной файл: —")
            self.convert_btn.setEnabled(False)

    def find_uic_executable(self) -> str:
        """Ищет pyside6-uic в папке текущего виртуального окружения (Scripts / bin)."""
        scripts_dir = Path(sys.executable).parent
        exe_name = "pyside6-uic.exe" if os.name == "nt" else "pyside6-uic"
        local_uic = scripts_dir / exe_name
        if local_uic.exists():
            return str(local_uic)
        return "pyside6-uic"  # Fallback на системный PATH

    def convert_file(self):
        ui_path = Path(self.ui_path_edit.text().strip())
        if not ui_path.exists():
            QMessageBox.warning(self, "Ошибка", f"Файл не найден:\n{ui_path}")
            return

        out_path = self.get_output_path(str(ui_path))
        uic_bin = self.find_uic_executable()
        cmd = [uic_bin, str(ui_path), "-o", str(out_path)]

        self.log_edit.append(f"> Выполняю: pyside6-uic \"{ui_path.name}\" -o \"{out_path.name}\"")

        try:
            # creationflags скрывает мигающее чёрное окно консоли на Windows
            creation_flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                creationflags=creation_flags
            )

            if result.returncode == 0:
                self.log_edit.append(f"[OK] Успешно создан файл: {out_path}\n")
            else:
                err_text = result.stderr.strip() or result.stdout.strip() or "Неизвестная ошибка"
                self.log_edit.append(f"[ОШИБКА] Код {result.returncode}:\n{err_text}\n")
                QMessageBox.critical(self, "Ошибка конвертации", err_text)

        except FileNotFoundError:
            msg = "Утилита pyside6-uic не найдена. Убедитесь, что пакет PySide6 установлен в текущем venv."
            self.log_edit.append(f"[ОШИБКА] {msg}\n")
            QMessageBox.critical(self, "Не найдено", msg)
        except Exception as e:
            self.log_edit.append(f"[ОШИБКА] {e}\n")
            QMessageBox.critical(self, "Сбой", str(e))

    # Поддержка Drag-and-Drop (.ui файл можно просто бросить в окно)
    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            urls = event.mimeData().urls()
            if urls and urls[0].toLocalFile().lower().endswith(".ui"):
                event.acceptProposedAction()

    def dropEvent(self, event):
        urls = event.mimeData().urls()
        if urls:
            self.ui_path_edit.setText(urls[0].toLocalFile())


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = UiConverterWindow()
    win.show()
    sys.exit(app.exec())
