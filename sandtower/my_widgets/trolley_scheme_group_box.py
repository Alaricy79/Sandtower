import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QBrush, QColor, QIntValidator, QPainter
from PySide6.QtSvgWidgets import QGraphicsSvgItem
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QFrame,
    QGraphicsScene,
    QGraphicsView,
    QGroupBox,
    QHBoxLayout,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


@dataclass
class FieldSpec:
    """Описание одной переменной на чертеже."""
    key: str
    label: str
    x: float
    y: float
    default: int = 0
    unit: str = "мм"


@dataclass
class SchemeTemplate:
    """Модель шаблона (пара SVG + JSON)."""
    id: str
    title: str
    svg_path: Path
    fields: List[FieldSpec] = field(default_factory=list)


class DimensionLineEdit(QLineEdit):
    """Компактное поле ввода размера прямо поверх размерной линии."""

    def __init__(self, spec: FieldSpec, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.spec = spec
        self.setFixedSize(68, 28)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setValidator(QIntValidator(0, 99999, self))
        self.setText(str(spec.default))
        self.setToolTip(f"{spec.label} ({spec.unit})")

        self.setStyleSheet("""
            QLineEdit {
                background-color: #ffffff;
                border: 1.5px solid #8c959f;
                border-radius: 4px;
                color: #1f2328;
                font-size: 14px;
                font-weight: 700;
                padding: 0px 4px;
            }
            QLineEdit:hover {
                border: 1.5px solid #0969da;
                background-color: #f6f8fa;
            }
            QLineEdit:focus {
                border: 2px solid #0969da;
                background-color: #ffffff;
            }
        """)


class SchemeCanvasView(QGraphicsView):
    """Холст для рендеринга SVG и привязанных к нему полей ввода."""

    valueChanged = Signal(str, int)

    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self._scene = QGraphicsScene(self)
        self.setScene(self._scene)
        self.setAcceptDrops(True)
        self.setRenderHint(QPainter.RenderHint.Antialiasing)
        self.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.setBackgroundBrush(QBrush(QColor("#ffffff")))
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        self._inputs: Dict[str, DimensionLineEdit] = {}
        self._svg_item: Optional[QGraphicsSvgItem] = None

    def load_template(self, template: SchemeTemplate, saved_values: Optional[Dict[str, Any]] = None):
        """Очищает сцену, загружает SVG и расставляет поля ввода по координатам."""
        self._scene.clear()
        self._inputs.clear()
        self._svg_item = None

        if not template.svg_path.exists():
            return

        self._svg_item = QGraphicsSvgItem(str(template.svg_path))
        self._scene.addItem(self._svg_item)

        bounds = self._svg_item.boundingRect()
        self._scene.setSceneRect(bounds)

        saved_values = saved_values or {}

        for f_spec in template.fields:
            editor = DimensionLineEdit(f_spec)
            if f_spec.key in saved_values and saved_values[f_spec.key] is not None:
                editor.setText(str(saved_values[f_spec.key]))

            editor.editingFinished.connect(
                lambda k=f_spec.key, ed=editor: self._on_editor_finished(k, ed)
            )

            proxy = self._scene.addWidget(editor)
            proxy.setPos(f_spec.x - editor.width() / 2, f_spec.y - editor.height() / 2)
            self._inputs[f_spec.key] = editor

        self._fit_scene()

    def _on_editor_finished(self, key: str, editor: DimensionLineEdit):
        text = editor.text().strip()
        val = int(text) if text.isdigit() else 0
        if not text:
            editor.setText("0")
        self.valueChanged.emit(key, val)

    def get_values(self) -> Dict[str, int]:
        result = {}
        for key, editor in self._inputs.items():
            text = editor.text().strip()
            result[key] = int(text) if text.isdigit() else 0
        return result

    def set_values(self, values: Dict[str, Any]):
        for key, val in values.items():
            if key in self._inputs and val is not None:
                self._inputs[key].setText(str(val))

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._fit_scene()

    def _fit_scene(self):
        if self._svg_item is not None:
            self.fitInView(self._scene.sceneRect(), Qt.AspectRatioMode.KeepAspectRatio)

    def _can_forward_drop(self) -> bool:
        """Проверяет, что сейчас открыта заглушка (схема без полей) и задан целевой виджет."""
        parent_gb = self.parent()
        if not isinstance(parent_gb, TrolleySchemeGroupBox):
            return False
        if parent_gb._drop_target is None:
            return False
        # Считаем схему заглушкой, если у нее id == 'custom_trolley' (или нет полей ввода)
        if 0 <= parent_gb._current_index < len(parent_gb._templates):
            tpl = parent_gb._templates[parent_gb._current_index]
            return tpl.id == "custom_trolley"
        return False

    def _is_stub_active(self) -> bool:
        """Проверяет, что сейчас открыта заглушка нестандартного токоподвода."""
        parent_gb = self.parent()
        if not isinstance(parent_gb, TrolleySchemeGroupBox):
            return False
        if 0 <= parent_gb._current_index < len(parent_gb._templates):
            return parent_gb._templates[parent_gb._current_index].id == "custom_trolley"
        return False

    def _get_target_list(self):
        parent_gb = self.parent()
        if isinstance(parent_gb, TrolleySchemeGroupBox) and parent_gb._drop_target is not None:
            target = parent_gb._drop_target
            return getattr(target, "lw_files", target)
        return None

    def dragEnterEvent(self, event):
        if not self._is_stub_active():
            event.ignore()
            return

        target_list = self._get_target_list()
        if target_list is not None:
            target_list.dragEnterEvent(event)
        else:
            # Даже если связи с FilesGroupBox еще нет, принимаем файл, чтобы показать сообщение при сбросе
            mime = event.mimeData()
            if mime.hasUrls() or mime.hasFormat("FileGroupDescriptorW") or mime.hasFormat("FileGroupDescriptor"):
                event.acceptProposedAction()
            else:
                event.ignore()

        if event.isAccepted():
            self.setStyleSheet("QGraphicsView { border: 2px dashed #2b79c2; border-radius: 6px; }")

    def dragMoveEvent(self, event):
        if self._is_stub_active():
            event.acceptProposedAction()
        else:
            event.ignore()

    def dragLeaveEvent(self, event):
        self.setStyleSheet("")
        target_list = self._get_target_list()
        if target_list is not None and hasattr(target_list, "dragLeaveEvent"):
            target_list.dragLeaveEvent(event)

    def dropEvent(self, event):
        self.setStyleSheet("")
        if not self._is_stub_active():
            event.ignore()
            return

        parent_gb = self.parent()
        target = getattr(parent_gb, "_drop_target", None)
        target_list = self._get_target_list()

        if target is None or target_list is None:
            QMessageBox.information(
                self,
                "Прикрепление файлов",
                "Виджет схемы троллей пока не связан с разделом «Файлы».\n"
                "Добавьте эскиз напрямую через блок прикреплённых файлов."
            )
            event.ignore()
            return

        if not target.isEnabled():
            QMessageBox.information(
                self,
                "Прикрепление файлов",
                "Раздел «Файлы» сейчас недоступен.\n"
                "Сначала сохраните карточку цеха, чтобы прикреплять документы."
            )
            event.ignore()
            return

        target_list.dropEvent(event)




class TrolleySchemeGroupBox(QGroupBox):
    """
    Виджет выбора и настройки схемы троллейного шинопровода для цеха.
    Поддерживает Promote в Qt Designer из QGroupBox.
    """

    schemeDataChanged = Signal(dict)

    def __init__(self, parent: Optional[QWidget] = None, templates_dir: Optional[str | Path] = None):
        super().__init__(parent)
        if not self.title():
            self.setTitle("Схема троллейных линий")

        self._templates: List[SchemeTemplate] = []
        self._current_index: int = -1
        self._cached_values: Dict[str, Dict[str, int]] = {}
        self._drop_target: Optional[QWidget] = None
        self._init_ui()

        base_dir = Path(__file__).parent.resolve()
        default_dir = Path(templates_dir) if templates_dir else base_dir / "templates" / "trolleys"
        print("Ищу шаблоны здесь:", default_dir)
        if default_dir.exists():
            self.set_templates_dir(default_dir)

    def _init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(8, 12, 8, 8)
        main_layout.setSpacing(6)

        nav_layout = QHBoxLayout()
        nav_layout.setSpacing(4)

        self.btn_prev = QPushButton("◀")
        self.btn_prev.setFixedSize(28, 26)
        self.btn_prev.setToolTip("Предыдущая схема")
        self.btn_prev.clicked.connect(self.prev_scheme)

        self.combo_schemes = QComboBox()
        self.combo_schemes.setMinimumHeight(26)
        self.combo_schemes.currentIndexChanged.connect(self._on_combo_changed)

        self.btn_next = QPushButton("▶")
        self.btn_next.setFixedSize(28, 26)
        self.btn_next.setToolTip("Следующая схема")
        self.btn_next.clicked.connect(self.next_scheme)

        nav_layout.addWidget(self.btn_prev)
        nav_layout.addWidget(self.combo_schemes, stretch=1)
        nav_layout.addWidget(self.btn_next)

        self.canvas = SchemeCanvasView(self)
        self.canvas.setMinimumSize(320, 280)
        self.canvas.valueChanged.connect(self._on_field_value_changed)

        main_layout.addLayout(nav_layout)
        main_layout.addWidget(self.canvas, stretch=1)

    def set_templates_dir(self, directory: str | Path):
        """Загружает все пары JSON + SVG из указанной директории."""
        dir_path = Path(directory)
        self._templates.clear()
        self.combo_schemes.blockSignals(True)
        self.combo_schemes.clear()

        if dir_path.exists() and dir_path.is_dir():
            for json_file in sorted(dir_path.glob("*.json")):
                try:
                    raw = json.loads(json_file.read_text(encoding="utf-8"))
                    svg_path = dir_path / raw["svg_file"]
                    fields = [
                        FieldSpec(
                            key=f["key"],
                            label=f.get("label", f["key"]),
                            x=float(f["x"]),
                            y=float(f["y"]),
                            default=int(f.get("default", 0)),
                            unit=f.get("unit", "мм"),
                        )
                        for f in raw.get("fields", [])
                    ]
                    tpl = SchemeTemplate(
                        id=raw["id"],
                        title=raw.get("title", raw["id"]),
                        svg_path=svg_path,
                        fields=fields,
                    )
                    self._templates.append(tpl)
                    self.combo_schemes.addItem(tpl.title, tpl.id)
                except Exception as exc:
                    print(f"[TrolleySchemeGroupBox] Ошибка чтения шаблона {json_file}: {exc}")

        self.combo_schemes.blockSignals(False)

        if self._templates:
            self._select_index(0)
        else:
            self._current_index = -1

        self._update_nav_buttons()

    def set_drop_target(self, target_widget: Optional[QWidget]):
        """Указывает виджет (например, FilesGroupBox), куда перенаправлять файлы при сбросе на заглушку."""
        self._drop_target = target_widget

    def prev_scheme(self):
        if not self._templates:
            return
        new_idx = (self._current_index - 1) % len(self._templates)
        self._select_index(new_idx)

    def next_scheme(self):
        if not self._templates:
            return
        new_idx = (self._current_index + 1) % len(self._templates)
        self._select_index(new_idx)

    def _on_combo_changed(self, index: int):
        if 0 <= index < len(self._templates) and index != self._current_index:
            self._select_index(index)

    def _select_index(self, index: int, save_current: bool = True):
        if save_current and 0 <= self._current_index < len(self._templates):
            prev_tpl = self._templates[self._current_index]
            self._cached_values[prev_tpl.id] = self.canvas.get_values()

        self._current_index = index
        self.combo_schemes.blockSignals(True)
        self.combo_schemes.setCurrentIndex(index)
        self.combo_schemes.blockSignals(False)

        tpl = self._templates[index]
        saved = self._cached_values.get(tpl.id)
        self.canvas.load_template(tpl, saved_values=saved)
        self._update_nav_buttons()
        self.schemeDataChanged.emit(self.get_data())

    def _update_nav_buttons(self):
        has_multiple = len(self._templates) > 1
        self.btn_prev.setEnabled(has_multiple)
        self.btn_next.setEnabled(has_multiple)
        self.combo_schemes.setEnabled(len(self._templates) > 0)

    def _on_field_value_changed(self, key: str, value: int):
        if 0 <= self._current_index < len(self._templates):
            tpl_id = self._templates[self._current_index].id
            self._cached_values.setdefault(tpl_id, {})[key] = value
            self.schemeDataChanged.emit(self.get_data())

    def get_data(self) -> Dict[str, Any]:
        """Возвращает ID схемы, имя SVG-файла и все введенные размеры для сохранения в БД."""
        if not (0 <= self._current_index < len(self._templates)):
            return {"scheme_id": None, "svg_file": None, "params": {}}

        tpl = self._templates[self._current_index]
        return {
            "scheme_id": tpl.id,
            "svg_file": tpl.svg_path.name,
            "params": self.canvas.get_values(),
        }

    def set_data(self, data: Optional[Dict[str, Any]]):
            """Загружает сохраненную схему и значения размеров из БД цеха."""
            if not data or not self._templates:
                return

            scheme_id = data.get("scheme_id")
            svg_file = data.get("svg_file")
            params = data.get("params") or {}

            for idx, tpl in enumerate(self._templates):
                if (scheme_id and tpl.id == scheme_id) or (svg_file and tpl.svg_path.name == svg_file):
                    # Приводим ключи и значения к нужному виду и кладем в кэш ДО переключения
                    clean_params = {str(k): int(v) for k, v in params.items() if v is not None}
                    self._cached_values[tpl.id] = clean_params
                    self._select_index(idx, save_current=False)
                    self.canvas.set_values(clean_params)
                    return


if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)
    w = TrolleySchemeGroupBox()
    w.resize(480, 460)
    w.schemeDataChanged.connect(lambda d: print("Изменено:", d))
    w.show()
    sys.exit(app.exec())
