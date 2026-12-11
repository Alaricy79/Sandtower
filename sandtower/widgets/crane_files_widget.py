import sys
import os
import re
import struct
import shutil
import tempfile
from pathlib import Path
from PySide6.QtWidgets import QListWidget, QListWidgetItem, QMessageBox, QFileDialog, QApplication
from PySide6.QtCore import Qt, Signal, QUrl
from PySide6.QtGui import QDesktopServices

try:
    import win32com.client
    HAS_WIN32 = True
except ImportError:
    HAS_WIN32 = False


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

    def set_files(self, file_paths: list[str | Path]):
        """Показывает конкретный набор файлов, связанный с выбранным краном."""
        self.clear()
        for raw_path in file_paths:
            path = Path(raw_path)
            self._add_item_to_ui(path.name, str(path))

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

    # --- Извлечение файлов и писем из Outlook ---

    @staticmethod
    def _sanitize_filename(name: str) -> str:
        return re.sub(r'[\\/*?:"<>|]', "_", name).strip()

    def _is_outlook_drag(self, mime_data) -> bool:
        return mime_data.hasFormat("FileGroupDescriptorW") or mime_data.hasFormat("FileGroupDescriptor")

    def _extract_outlook_items(self, mime_data, temp_dir: Path) -> list[Path]:
        """Извлекает письма (.msg) или вложения из активного окна Outlook во временную папку."""
        if not HAS_WIN32:
            QMessageBox.warning(
                self,
                "Отсутствует библиотека",
                "Для перетаскивания из Outlook установите пакет pywin32:\npip install pywin32"
            )
            return []

        saved_paths = []
        dragged_names = []

        if mime_data.hasFormat("FileGroupDescriptorW"):
            raw_desc = bytes(mime_data.data("FileGroupDescriptorW"))
            if len(raw_desc) >= 4:
                count = struct.unpack("<I", raw_desc[:4])[0]
                record_size = 592
                for i in range(count):
                    offset = 4 + i * record_size
                    if offset + record_size <= len(raw_desc):
                        name_bytes = raw_desc[offset + 72 : offset + record_size]
                        name = name_bytes.decode("utf-16-le", errors="ignore").split("\x00")[0]
                        if name:
                            dragged_names.append(name)

        if not dragged_names:
            return saved_paths

        try:
            outlook = win32com.client.GetActiveObject("Outlook.Application")
            explorer = outlook.ActiveExplorer()
            selection = explorer.Selection
        except Exception as e:
            QMessageBox.warning(self, "Ошибка Outlook", f"Не удалось получить данные из Outlook:\n{e}")
            return saved_paths

        # Вариант 1: Перетаскиваются сами письма (.msg)
        if all(name.lower().endswith(".msg") for name in dragged_names):
            for i in range(1, selection.Count + 1):
                item = selection.Item(i)
                subj = self._sanitize_filename(getattr(item, "Subject", f"mail_{i}")) or f"mail_{i}"
                file_path = self._get_unique_path(temp_dir, f"{subj}.msg")
                try:
                    item.SaveAs(str(file_path), 3)  # 3 = olMSG
                    saved_paths.append(file_path)
                except Exception as e:
                    print(f"Не удалось сохранить письмо '{subj}': {e}")

        # Вариант 2: Перетаскиваются вложения (одно или несколько)
        else:
            target_names_lower = {name.lower() for name in dragged_names}
            active_window = outlook.ActiveWindow()
            current_item = getattr(active_window, "CurrentItem", None)
            if current_item is None and selection.Count > 0:
                current_item = selection.Item(1)

            if current_item and hasattr(current_item, "Attachments"):
                for i in range(1, current_item.Attachments.Count + 1):
                    att = current_item.Attachments.Item(i)
                    if att.FileName.lower() in target_names_lower:
                        safe_name = self._sanitize_filename(att.FileName)
                        file_path = self._get_unique_path(temp_dir, safe_name)
                        try:
                            att.SaveAsFile(str(file_path))
                            saved_paths.append(file_path)
                        except Exception as e:
                            print(f"Не удалось сохранить вложение '{safe_name}': {e}")

        return saved_paths

    # --- События Drag & Drop ---

    def dragEnterEvent(self, event):
        mime = event.mimeData()
        if mime.hasUrls() or self._is_outlook_drag(mime):
            event.acceptProposedAction()
            self._set_hover_style()
        else:
            event.ignore()

    def dragMoveEvent(self, event):
        mime = event.mimeData()
        if mime.hasUrls() or self._is_outlook_drag(mime):
            event.acceptProposedAction()
        else:
            event.ignore()

    def dragLeaveEvent(self, event):
        self._set_default_style()

    def dropEvent(self, event):
        self._set_default_style()
        mime = event.mimeData()

        if mime.hasUrls():
            local_paths = [url.toLocalFile() for url in mime.urls() if url.isLocalFile()]
            if local_paths:
                self.add_files(local_paths)
                event.acceptProposedAction()
            return

        if self._is_outlook_drag(mime):
            temp_dir = Path(tempfile.mkdtemp(prefix="sandtower_outlook_"))
            try:
                extracted_paths = self._extract_outlook_items(mime, temp_dir)
                if extracted_paths:
                    self.add_files(extracted_paths)
                    event.acceptProposedAction()
            finally:
                shutil.rmtree(temp_dir, ignore_errors=True)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Delete:
            self.remove_selected_file()
        else:
            super().keyPressEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CraneFilesListWidget()
    window.show()
