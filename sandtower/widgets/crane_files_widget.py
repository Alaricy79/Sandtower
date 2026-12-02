import sys
import os
import shutil
from pathlib import Path
from PySide6.QtWidgets import QListWidget, QListWidgetItem, QMessageBox, QFileDialog, QApplication
from PySide6.QtCore import Qt, Signal, QUrl
from PySide6.QtGui import QDesktopServices


class CraneFilesListWidget(QListWidget):
    # Сигналы на будущее — пригодятся, когда подключите SQLite
    file_added = Signal(str, str)    # (путь_сохранения, имя_файла)
    file_removed = Signal(str)       # (путь_сохранения)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.storage_dir = Path("data/crane_files")

        self.setAcceptDrops(True)
        self.setDragDropMode(QListWidget.DragDropMode.DropOnly)
        self.setAlternatingRowColors(True)

        # Двойной клик открывает файл (Excel, Word, PDF, Outlook)
        self.itemDoubleClicked.connect(self._open_file)
        self._set_default_style()

    def _set_default_style(self):
        self.setStyleSheet("""
            QListWidget {
                border: 2px dashed #888;
                border-radius: 6px;
                padding: 4px;
                background-color: #fafafa;
            }
        """)

    def _set_hover_style(self):
        self.setStyleSheet("""
            QListWidget {
                border: 2px dashed #2b79c2;
                border-radius: 6px;
                padding: 4px;
                background-color: #eef6fc;
            }
        """)

    def set_storage_folder(self, folder_path: str | Path):
        """Позволяет задать папку для конкретного крана и подгрузить уже лежащие там файлы."""
        self.storage_dir = Path(folder_path)
        self.clear()
        if self.storage_dir.exists():
            for file_path in sorted(self.storage_dir.iterdir()):
                if file_path.is_file():
                    self._add_item_to_ui(file_path.name, str(file_path))

    def add_files(self, file_paths: list[str | Path]):
        """Копирует переданные файлы в папку хранения и добавляет их в список."""
        self.storage_dir.mkdir(parents=True, exist_ok=True)

        for raw_path in file_paths:
            src_path = Path(raw_path)
            if not src_path.is_file():
                continue

            dst_path = self._get_unique_path(self.storage_dir, src_path.name)
            shutil.copy2(src_path, dst_path)

            saved_path = str(dst_path)
            self._add_item_to_ui(dst_path.name, saved_path)
            self.file_added.emit(saved_path, dst_path.name)

    def add_files_via_dialog(self):
        """Открывает стандартный проводник для выбора файлов кнопкой."""
        files, _ = QFileDialog.getOpenFileNames(
            self,
            "Выберите файлы заказчика",
            "",
            "Все файлы (*.*);;Документы (*.pdf *.doc *.docx *.xls *.xlsx *.msg)"
        )
        if files:
            self.add_files(files)

    def remove_selected_file(self):
        """Удаляет выделенный в списке файл с диска и из виджета."""
        item = self.currentItem()
        if not item:
            return

        file_path = item.data(Qt.ItemDataRole.UserRole)
        reply = QMessageBox.question(
            self,
            "Удаление файла",
            f"Удалить файл «{item.text()}»?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            if file_path and os.path.exists(file_path):
                os.remove(file_path)
            self.takeItem(self.row(item))
            self.file_removed.emit(file_path)

    def _add_item_to_ui(self, file_name: str, file_path: str):
        item = QListWidgetItem(file_name)
        item.setData(Qt.ItemDataRole.UserRole, file_path)
        item.setToolTip(f"Двойной клик — открыть\nDel — удалить\nФайл: {file_path}")
        self.addItem(item)

    def _get_unique_path(self, folder: Path, filename: str) -> Path:
        candidate = folder / filename
        counter = 1
        stem = Path(filename).stem
        suffix = Path(filename).suffix
        while candidate.exists():
            candidate = folder / f"{stem}_{counter}{suffix}"
            counter += 1
        return candidate

    def _open_file(self, item: QListWidgetItem):
        file_path = item.data(Qt.ItemDataRole.UserRole)
        if file_path and os.path.exists(file_path):
            QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.abspath(file_path)))
        else:
            QMessageBox.warning(self, "Файл не найден", f"Не удалось найти файл:\n{file_path}")

    # --- События Drag & Drop ---

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
            self._set_hover_style()
        else:
            event.ignore()

    def dragMoveEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dragLeaveEvent(self, event):
        self._set_default_style()

    def dropEvent(self, event):
        self._set_default_style()
        urls = event.mimeData().urls()
        if urls:
            local_paths = [url.toLocalFile() for url in urls]
            self.add_files(local_paths)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Delete:
            self.remove_selected_file()
        else:
            super().keyPressEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CraneFilesListWidget()
    window.show()
    sys.exit(app.exec())