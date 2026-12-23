import json
import urllib.request
from urllib.parse import urlparse, urlunparse, unquote, quote

import sys
import os
import re
import struct
import subprocess
import shutil
import tempfile
from pathlib import Path
from PySide6.QtWidgets import (
    QGroupBox,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QFileDialog,
    QFileIconProvider,
    QInputDialog,
    QMenu,
    QApplication,
)
from PySide6.QtCore import Qt, Signal, QUrl, QFileInfo, QSize
from PySide6.QtGui import QDesktopServices, QColor, QAction

try:
    import win32com.client
    HAS_WIN32 = True
except ImportError:
    HAS_WIN32 = False


class FilesListWidget(QListWidget):
    """Универсальный список файлов с поддержкой Drag & Drop (проводник, браузер, Outlook) и комментариев."""

    META_FILENAME = "_meta.json"
    ROLE_FILE_PATH = Qt.ItemDataRole.UserRole
    ROLE_FILE_NAME = Qt.ItemDataRole.UserRole + 1

    file_added = Signal(str, str)       # (путь_сохранения, имя_файла)
    file_removed = Signal(str)          # (путь_сохранения)
    comment_changed = Signal(str, str)  # (путь_сохранения, текст_комментария)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.storage_dir = Path("data/files")
        self.dialog_title = "Выберите файлы"
        self.file_filter = "Все файлы (*.*);;Документы (*.pdf *.doc *.docx *.xls *.xlsx *.msg)"
        self._comments: dict[str, str] = {}

        self._icon_provider = QFileIconProvider()
        self._icon_cache = {}
        self.setIconSize(QSize(20, 20))

        self.setAcceptDrops(True)
        self.setDragDropMode(QListWidget.DragDropMode.DropOnly)
        self.setAlternatingRowColors(True)

        self.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.customContextMenuRequested.connect(self._show_context_menu)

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

    # --- Работа с метаданными (_meta.json) ---

    @property
    def _meta_path(self) -> Path:
        return self.storage_dir / self.META_FILENAME

    def _load_meta(self) -> dict[str, str]:
        if self._meta_path.exists():
            try:
                data = json.loads(self._meta_path.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    return {str(k): str(v) for k, v in data.items() if v}
            except Exception as e:
                print(f"Ошибка чтения {self._meta_path}: {e}")
        return {}

    def _save_meta(self):
        cleaned = {k: v.strip() for k, v in self._comments.items() if v and v.strip()}
        self._comments = cleaned

        if not cleaned:
            if self._meta_path.exists():
                try:
                    self._meta_path.unlink()
                except OSError:
                    pass
            return

        self.storage_dir.mkdir(parents=True, exist_ok=True)
        try:
            self._meta_path.write_text(
                json.dumps(cleaned, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
        except Exception as e:
            print(f"Ошибка записи {self._meta_path}: {e}")
    def set_storage_folder(self, folder_path: str | Path):
        """Задаёт папку для хранения файлов и подгружает файлы и комментарии."""
        self.storage_dir = Path(folder_path)
        self.clear()
        self._comments = self._load_meta()

        if self.storage_dir.exists():
            existing_names = set()
            for file_path in sorted(self.storage_dir.iterdir()):
                if file_path.is_file() and file_path.name != self.META_FILENAME:
                    existing_names.add(file_path.name)
                    self._add_item_to_ui(file_path.name, str(file_path))

            stale_keys = [name for name in self._comments if name not in existing_names]
            if stale_keys:
                for key in stale_keys:
                    del self._comments[key]
                self._save_meta()

    def set_files(self, file_paths: list[str | Path]):
        """Отображает конкретный набор файлов."""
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
        """Открывает стандартный проводник для выбора файлов."""
        files, _ = QFileDialog.getOpenFileNames(
            self,
            self.dialog_title,
            "",
            self.file_filter,
        )
        if files:
            self.add_files(files)

    def _get_file_icon(self, file_path: str):
        ext = Path(file_path).suffix.lower()
        if ext in ("", ".exe", ".lnk", ".ico"):
            return self._icon_provider.icon(QFileInfo(file_path))
        if ext not in self._icon_cache:
            self._icon_cache[ext] = self._icon_provider.icon(QFileInfo(file_path))
        return self._icon_cache[ext]

    def _add_item_to_ui(self, file_name: str, file_path: str):
        item = QListWidgetItem()
        item.setIcon(self._get_file_icon(file_path))
        item.setData(self.ROLE_FILE_PATH, file_path)
        item.setData(self.ROLE_FILE_NAME, file_name)
        self.addItem(item)
        self._refresh_item_appearance(item)

    def _refresh_item_appearance(self, item: QListWidgetItem):
        """Обновляет текст, подсветку и подсказку элемента в зависимости от комментария."""
        file_path = item.data(self.ROLE_FILE_PATH)
        file_name = item.data(self.ROLE_FILE_NAME) or Path(file_path).name
        comment = self._comments.get(file_name, "").strip()

        if comment:
            single_line = " ".join(comment.splitlines())
            preview = single_line if len(single_line) <= 45 else single_line[:42] + "..."
            item.setText(f"{file_name}   [💬 {preview}]")
            item.setBackground(QColor("#fff8dc"))
            item.setToolTip(
                f"💬 Комментарий:\n{comment}\n\n"
                f"────────────────────\n"
                f"Двойной клик — открыть | ПКМ — изменить комментарий\n"
                f"Файл: {file_path}"
            )
        else:
            item.setText(file_name)
            item.setData(Qt.ItemDataRole.BackgroundRole, None)
            item.setToolTip(
                f"Двойной клик — открыть | ПКМ — добавить комментарий\n"
                f"Файл: {file_path}"
            )
    # --- Контекстное меню и работа с комментариями ---

    def _show_context_menu(self, pos):
        item = self.itemAt(pos)
        if not item:
            return

        self.setCurrentItem(item)
        file_name = item.data(self.ROLE_FILE_NAME)
        has_comment = bool(self._comments.get(file_name, "").strip())

        menu = QMenu(self)
        bold_font = menu.font()
        bold_font.setBold(True)

        act_open = QAction("Открыть файл", self)
        act_open.triggered.connect(lambda: self._open_file(item))
        menu.addAction(act_open)

        act_show_in_explorer = QAction("Показать в проводнике", self)
        act_show_in_explorer.triggered.connect(lambda: self._show_in_explorer(item))
        menu.addAction(act_show_in_explorer)

        act_rename = QAction("Переименовать файл...", self)
        act_rename.triggered.connect(lambda: self._rename_file(item))
        menu.addAction(act_rename)

        menu.addSeparator()

        if has_comment:
            act_edit_comment = QAction("Редактировать комментарий...", self)
            act_edit_comment.setFont(bold_font)
            act_edit_comment.triggered.connect(lambda: self._edit_comment(item))
            menu.addAction(act_edit_comment)

            act_del_comment = QAction("Удалить комментарий", self)
            act_del_comment.setFont(bold_font)
            act_del_comment.triggered.connect(lambda: self._delete_comment(item))
            menu.addAction(act_del_comment)
        else:
            act_add_comment = QAction("Добавить комментарий...", self)
            act_add_comment.setFont(bold_font)
            act_add_comment.triggered.connect(lambda: self._edit_comment(item))
            menu.addAction(act_add_comment)

        menu.addSeparator()

        act_remove = QAction("Удалить файл", self)
        act_remove.triggered.connect(self.remove_selected_file)
        menu.addAction(act_remove)

        menu.exec(self.mapToGlobal(pos))



    def _edit_comment(self, item: QListWidgetItem):
        file_name = item.data(self.ROLE_FILE_NAME)
        file_path = item.data(self.ROLE_FILE_PATH)
        current_comment = self._comments.get(file_name, "")

        text, ok = QInputDialog.getMultiLineText(
            self,
            "Комментарий к файлу",
            f"Файл: {file_name}\nВведите описание или примечание:",
            current_comment,
        )
        if not ok:
            return

        cleaned = text.strip()
        if cleaned:
            self._comments[file_name] = cleaned
        else:
            self._comments.pop(file_name, None)

        self._save_meta()
        self._refresh_item_appearance(item)
        self.comment_changed.emit(file_path, cleaned)

    def _delete_comment(self, item: QListWidgetItem):
        file_name = item.data(self.ROLE_FILE_NAME)
        file_path = item.data(self.ROLE_FILE_PATH)

        if file_name in self._comments:
            del self._comments[file_name]
            self._save_meta()
            self._refresh_item_appearance(item)
            self.comment_changed.emit(file_path, "")

    def _show_in_explorer(self, item: QListWidgetItem):
        """Открывает папку в проводнике Windows и выделяет нужный файл."""
        file_path = item.data(self.ROLE_FILE_PATH)
        if not file_path or not os.path.exists(file_path):
            QMessageBox.warning(self, "Файл не найден", f"Не удалось найти файл:\n{file_path}")
            return

        abs_path = os.path.abspath(file_path)
        if os.name == "nt":
            subprocess.Popen(["explorer", "/select,", abs_path])
        else:
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(Path(abs_path).parent)))

    def _rename_file(self, item: QListWidgetItem):
        """Переименовывает файл на диске, обновляет иконку и переносит комментарий в _meta.json."""
        old_path_str = item.data(self.ROLE_FILE_PATH)
        old_name = item.data(self.ROLE_FILE_NAME)

        if not old_path_str or not os.path.exists(old_path_str):
            QMessageBox.warning(self, "Файл не найден", f"Не удалось найти файл:\n{old_path_str}")
            return

        old_path = Path(old_path_str)
        new_raw_name, ok = QInputDialog.getText(
            self,
            "Переименование файла",
            "Новое имя файла:",
            text=old_name,
        )
        if not ok:
            return

        new_name = self._sanitize_filename(new_raw_name)
        if not new_name or new_name == old_name:
            return

        # Если пользователь случайно стёр расширение — возвращаем исходное
        if not Path(new_name).suffix and old_path.suffix:
            new_name += old_path.suffix

        new_path = old_path.parent / new_name
        if new_path.exists():
            QMessageBox.warning(self, "Ошибка", f"Файл с именем «{new_name}» уже существует в папке.")
            return

        try:
            old_path.rename(new_path)
        except OSError as e:
            QMessageBox.warning(self, "Ошибка переименования", f"Не удалось переименовать файл:\n{e}")
            return

        # Переносим комментарий на новое имя файла в _meta.json
        if old_name in self._comments:
            self._comments[new_name] = self._comments.pop(old_name)
            self._save_meta()

        # Обновляем данные, иконку и внешний вид строки
        new_path_str = str(new_path)
        item.setData(self.ROLE_FILE_PATH, new_path_str)
        item.setData(self.ROLE_FILE_NAME, new_name)
        item.setIcon(self._get_file_icon(new_path_str))
        self._refresh_item_appearance(item)


    def remove_selected_file(self):
        """Удаляет выделенный в списке файл с диска, из виджета и из _meta.json."""
        item = self.currentItem()
        if not item:
            return

        file_path = item.data(self.ROLE_FILE_PATH)
        file_name = item.data(self.ROLE_FILE_NAME) or Path(file_path).name

        reply = QMessageBox.question(
            self,
            "Удаление файла",
            f"Удалить файл «{file_name}»?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply == QMessageBox.StandardButton.Yes:
            if file_path and os.path.exists(file_path):
                os.remove(file_path)

            if file_name in self._comments:
                del self._comments[file_name]
                self._save_meta()

            self.takeItem(self.row(item))
            self.file_removed.emit(file_path)
    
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
        file_path = item.data(self.ROLE_FILE_PATH)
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

    def _download_web_urls(self, urls: list[QUrl], temp_dir: Path) -> list[Path]:
        """Скачивает файлы по http/https ссылкам (например, из YouGile или браузера)."""
        downloaded_paths = []

        for qurl in urls:
            if qurl.scheme() not in ("http", "https"):
                continue

            raw_url = qurl.toString()
            parsed = urlparse(raw_url)

            raw_name = unquote(Path(parsed.path).name)
            safe_name = self._sanitize_filename(raw_name) or "downloaded_file"
            target_path = self._get_unique_path(temp_dir, safe_name)

            encoded_path = quote(unquote(parsed.path), safe="/:@!$&'()*+,;=-._~")
            encoded_query = quote(unquote(parsed.query), safe="=&?:@!$'()*+,;/-._~")
            safe_url = urlunparse(parsed._replace(path=encoded_path, query=encoded_query))

            try:
                req = urllib.request.Request(
                    safe_url,
                    headers={"User-Agent": "Mozilla/5.0"}
                )
                with urllib.request.urlopen(req, timeout=15) as response:
                    content_disp = response.headers.get("Content-Disposition", "")
                    match = re.search(r'filename\*?=(?:UTF-8\'\')?"?([^";]+)"?', content_disp, re.IGNORECASE)
                    if match:
                        header_name = self._sanitize_filename(unquote(match.group(1)))
                        if header_name:
                            target_path = self._get_unique_path(temp_dir, header_name)

                    with open(target_path, "wb") as out_file:
                        shutil.copyfileobj(response, out_file)

                downloaded_paths.append(target_path)
            except Exception as e:
                QMessageBox.warning(
                    self,
                    "Ошибка загрузки",
                    f"Не удалось скачать файл по ссылке:\n{raw_url}\n\nПричина: {e}"
                )

        return downloaded_paths

    def _extract_outlook_items(self, mime_data, temp_dir: Path) -> list[Path]:
        if not HAS_WIN32:
            QMessageBox.warning(
                self,
                "Отсутствует библиотека",
                "Для перетаскивания из Outlook установите пакет pywin32:\npip install pywin32",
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

        if all(name.lower().endswith(".msg") for name in dragged_names):
            for i in range(1, selection.Count + 1):
                item = selection.Item(i)
                subj = self._sanitize_filename(getattr(item, "Subject", f"mail_{i}")) or f"mail_{i}"
                file_path = self._get_unique_path(temp_dir, f"{subj}.msg")
                try:
                    item.SaveAs(str(file_path), 3)
                    saved_paths.append(file_path)
                except Exception as e:
                    print(f"Не удалось сохранить письмо '{subj}': {e}")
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
            web_urls = [url for url in mime.urls() if url.scheme() in ("http", "https")]

            if local_paths:
                self.add_files(local_paths)
                event.acceptProposedAction()

            if web_urls:
                temp_dir = Path(tempfile.mkdtemp(prefix="sandtower_web_"))
                try:
                    downloaded = self._download_web_urls(web_urls, temp_dir)
                    if downloaded:
                        self.add_files(downloaded)
                        event.acceptProposedAction()
                finally:
                    shutil.rmtree(temp_dir, ignore_errors=True)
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


class FilesGroupBox(QGroupBox):
    """Универсальный виджет-контейнер для прикрепления и управления файлами."""

    files_changed = Signal()

    def __init__(self, parent=None, title: str = "Прикреплённые файлы:"):
        super().__init__(title, parent)
        self._setup_ui()
        self._connect_signals()

    def _setup_ui(self):
        layout = QVBoxLayout(self)

        self.lw_files = FilesListWidget(self)
        layout.addWidget(self.lw_files)

        btn_layout = QHBoxLayout()
        self.pb_add = QPushButton("+ Добавить...", self)
        self.pb_remove = QPushButton("Удалить", self)
        btn_layout.addWidget(self.pb_add)
        btn_layout.addWidget(self.pb_remove)

        layout.addLayout(btn_layout)

    def _connect_signals(self):
        self.pb_add.clicked.connect(self.lw_files.add_files_via_dialog)
        self.pb_remove.clicked.connect(self.lw_files.remove_selected_file)

        model = self.lw_files.model()
        model.rowsInserted.connect(self.files_changed)
        model.rowsRemoved.connect(self.files_changed)
        model.modelReset.connect(self.files_changed)

    # --- Публичный API для любых форм ---

    def set_storage_folder(self, folder: Path | str):
        """Задаёт папку для хранения файлов конкретной сущности (крана, цеха и т.д.)."""
        self.lw_files.set_storage_folder(folder)

    def get_file_names(self) -> list[str]:
        return [
            self.lw_files.item(i).data(FilesListWidget.ROLE_FILE_NAME)
            for i in range(self.lw_files.count())
        ]

    def get_comments(self) -> dict[str, str]:
        """Возвращает словарь {имя_файла: комментарий} для текущей папки."""
        return dict(self.lw_files._comments)

    def count(self) -> int:
        return self.lw_files.count()

    def bind_to_entity(self, base_dir: str | Path, entity_type: str, entity_id: int | str | None):
        """Привязывает виджет к папке конкретной карточки по её типу и ID."""
        if entity_id is None:
            self.lw_files.clear()
            self.setEnabled(False)
            self.setToolTip("Сохраните карточку, чтобы прикреплять файлы")
            return

        self.setEnabled(True)
        self.setToolTip("")
        target_folder = Path(base_dir) / str(entity_type) / str(entity_id)
        self.set_storage_folder(target_folder)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    box = FilesGroupBox(title="Тестовые документы:")
    box.resize(450, 320)

    # Привязываем к тестовой папке рядом со скриптом
    base_dir = Path(__file__).resolve().parent / "test_attachments"
    box.bind_to_entity(base_dir, "cranes", 2)

    # Для наглядности можно вывести в консоль изменения комментариев
    box.lw_files.comment_changed.connect(
        lambda path, text: print(f"Комментарий обновлён [{Path(path).name}]: {text!r}")
    )

    box.show()
    sys.exit(app.exec())
