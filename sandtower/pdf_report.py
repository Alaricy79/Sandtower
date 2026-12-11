"""Экспорт карточки крана в аккуратно оформленный PDF средствами Qt."""

from __future__ import annotations

from datetime import datetime
from html import escape
from pathlib import Path

from PySide6.QtCore import QMarginsF
from PySide6.QtGui import QFont, QFontDatabase, QPageLayout, QPageSize, QTextDocument
from PySide6.QtPrintSupport import QPrinter


HOIST_PAIRS = {
    "Базовые параметры крана": (
        ("cap", "aux_cap", "Грузоподъёмность подъёма (т)"),
        ("cap_mode", "aux_mod", "Режим работы подъёма"),
        ("height", "aux_height", "Диапазон подъёма (м)"),
        ("hoist_speed", "aux_hoist_speed", "Скорость подъёма"),
    ),
    "Параметры компонентов": (
        ("n_ropes", "aux_n_ropes", "Ветвей каната на крюковой подвеске"),
        ("n_drum", "aux_n_drum", "Ветвей каната на барабане"),
        ("qnt_drums", "aux_qnt_drums", "Барабанов"),
        ("qnt_red", "aux_qnt_red", "Редукторов"),
        ("qnt_mot", "aux_qnt_mot", "Двигателей"),
        ("qnt_brake", "aux_qnt_brake", "Тормозов"),
        ("qnt_hooks", "aux_qnt_hooks", "Крюков"),
        ("drum_diam", "aux_drum_diam", "Диаметр барабана (мм)"),
        ("gripperty", "aux_gripperty", "Грейферное исполнение"),
    ),
    "Стандарты компонентов": (
        ("std_hook", "aux_std_hook", "Стандарт крюка"),
        ("std_rope", "aux_std_rope", "Стандарт каната"),
        ("std_hoist_red", "aux_std_hoist_red", "Стандарт редуктора"),
        ("std_hoist_mot", "aux_std_hoist_mot", "Стандарт двигателя"),
        ("std_hoist_brake", "aux_std_hoist_brake", "Стандарт тормоза"),
    ),
}


def _render_value(value) -> str:
    if value is None or value == "":
        return "—"
    if isinstance(value, dict):
        return _render_value(value.get("name"))
    if isinstance(value, bool):
        return "Да" if value else "Нет"
    if isinstance(value, float):
        return f"{value:g}"
    return str(value)


def _parameter_value(key: str, value) -> str:
    if key == "mod" and value is not None:
        value = f"A{value}"
    elif (key == "cap_mode" or key.endswith("_mod")) and value is not None:
        value = f"M{value}"
    return escape(_render_value(value))


def _rows(values: dict, labels: dict[str, str], speed_unit: str) -> str:
    rows = []
    for key, value in values.items():
        label = labels.get(key, key.replace("_", " ").capitalize())
        if key.endswith("speed"):
            unit = "м/мин" if key == "aux_trolley_speed" else speed_unit
            label = f"{label} ({unit})"
        elif key in {"cap", "aux_cap"}:
            label = f"{label} (т)"
        elif key in {"span", "height", "aux_height", "crane_way_length"}:
            label = f"{label} (м)"
        elif key in {"temp_min", "temp_max"}:
            label = f"{label} (°C)"
        rows.append(
            "<tr><th>" + escape(label) + "</th><td>" + _parameter_value(key, value) + "</td></tr>"
        )
    if not rows:
        rows.append('<tr><td colspan="2" class="empty">Нет параметров</td></tr>')
    return "<table class=\"params\"><tbody>" + "".join(rows) + "</tbody></table>"


def _paired_rows(values: dict, pairs: tuple, speed_unit: str) -> str:
    rows = []
    for main_key, aux_key, label in pairs:
        if main_key not in values and aux_key not in values:
            continue
        if main_key.endswith("speed"):
            label = f"{label} ({speed_unit})"
        rows.append(
            "<tr><th>" + escape(label) + "</th><td>"
            + _parameter_value(main_key, values.get(main_key))
            + "</td><td>"
            + _parameter_value(aux_key, values.get(aux_key))
            + "</td></tr>"
        )
    if not rows:
        return ""
    return (
        '<table class="paired"><thead><tr><th>Характеристика</th>'
        "<th>Главный подъём</th><th>Вспомогательный подъём</th></tr></thead>"
        "<tbody>" + "".join(rows) + "</tbody></table>"
    )


def _identity_row(label: str, value: str) -> str:
    return (
        "<tr><th>" + escape(label) + "</th><td>" + escape(value) + "</td></tr>"
    )


def create_crane_pdf(
    path: str,
    *,
    crane_name: str,
    crane_id: int | None,
    customer: dict | None,
    tender: dict | None,
    workshop: dict | None,
    sections: list[tuple[str, dict]],
    labels: dict[str, str],
    attachments: list[str],
    has_aux_hoist: bool = False,
    speed_unit: str = "м/мин",
) -> None:
    """Печатает карточку и разделы параметров в PDF формата A4."""
    customer_name = customer.get("name", "") if customer else "Не выбран"
    if customer and customer.get("property_form"):
        customer_name = f"{customer['property_form']} {customer_name}".strip()
    tender_name = tender.get("name", "") if tender else "Не выбран"
    workshop_name = workshop.get("name", "") if workshop else "Не выбран"
    identity = "<table class=\"identity\"><tbody>"
    identity += _identity_row(
        "Заказчик",
        f"{customer_name} (ID {customer['id']})" if customer else customer_name,
    )
    identity += _identity_row(
        "Тендер",
        f"{tender_name} (ID {tender['id']})" if tender else tender_name,
    )
    identity += _identity_row(
        "Цех",
        f"{workshop_name} (ID {workshop['id']})" if workshop else workshop_name,
    )
    identity += _identity_row(
        "Кран",
        f"{crane_name} (ID {crane_id})" if crane_id is not None else f"{crane_name} (новый)",
    )
    identity += "</tbody></table>"

    sections_html = []
    for index, (title, values) in enumerate(sections, start=1):
        if not has_aux_hoist:
            values = {key: value for key, value in values.items() if not key.startswith("aux_")}
        section_body = _rows(values, labels, speed_unit)
        if has_aux_hoist and title in HOIST_PAIRS:
            pairs = HOIST_PAIRS[title]
            paired_keys = {
                key for main_key, aux_key, _ in pairs for key in (main_key, aux_key)
            }
            shared = {key: value for key, value in values.items() if key not in paired_keys}
            section_body = _rows(shared, labels, speed_unit) + _paired_rows(
                values, pairs, speed_unit
            )
        sections_html.append(
            f"<h2><span>{index:02d}</span> {escape(title)}</h2>" + section_body
        )

    attachment_rows = "".join(
        "<tr><td class=\"file-number\">" + str(index) + ".</td><td>"
        + escape(item.rsplit("/", 1)[-1].rsplit("\\", 1)[-1])
        + "</td></tr>"
        for index, item in enumerate(attachments, start=1)
    )
    if not attachment_rows:
        attachment_rows = '<tr><td colspan="2" class="empty">Файлы не прикреплены</td></tr>'

    html = f"""<!DOCTYPE html>
    <html><head><meta charset="utf-8"><style>
      body {{ font-family: Arial, sans-serif; color: #233344; font-size: 8.5pt; }}
      .eyebrow {{ color: #54718a; font-size: 8pt; font-weight: bold; letter-spacing: 1px; }}
      h1 {{ color: #123b5d; font-size: 20pt; margin: 4px 0 3px; }}
      .subtitle {{ color: #667788; margin: 0 0 14px; }}
      h2 {{ color: #123b5d; font-size: 11.5pt; margin: 8px 0 3px; padding: 3px 7px;
            background: #eaf1f6; border-bottom: 1px solid #b9cbd9; page-break-after: avoid; }}
      h2 span {{ color: #6a879d; }}
      table {{ width: 100%; border-collapse: collapse; }}
      .identity {{ margin: 5px 0 7px; }}
      th, td {{ border-bottom: 1px solid #dce4ea; padding: 2px 6px; vertical-align: top; }}
      .identity th {{ width: 24%; text-align: left; color: #536b7d; background: #f5f8fa; }}
      .identity td {{ font-weight: bold; }}
      .params th {{ width: 62%; text-align: left; font-weight: normal; color: #536b7d; }}
      .params td {{ text-align: right; font-weight: bold; }}
      .paired {{ margin-top: 5px; }}
      .paired th, .paired td {{ border: 1px solid #dce4ea; padding: 3px 5px; }}
      .paired thead th {{ background: #f0f4f7; color: #536b7d; font-weight: bold; }}
      .paired th:first-child {{ width: 48%; text-align: left; font-weight: normal; }}
      .paired td {{ width: 26%; text-align: center; font-weight: bold; }}
      .files td {{ text-align: left; word-wrap: break-word; }}
      .files .file-number {{ width: 8%; color: #6a879d; font-weight: bold; }}
      .files td:last-child {{ font-weight: bold; }}
      .empty {{ color: #788896; font-style: italic; }}
      .footer {{ margin-top: 20px; color: #8a98a4; font-size: 8pt; }}
    </style></head><body>
      <div class="eyebrow">SANDTOWER · ТЕХНИЧЕСКАЯ КАРТОЧКА</div>
      <h1>{escape(crane_name)}</h1>
      <p class="subtitle">Сформировано {datetime.now().strftime('%d.%m.%Y %H:%M')}</p>
      {identity}
      {''.join(sections_html)}
      <h2><span>{len(sections) + 1:02d}</span> Файлы крана</h2>
      <table class="params files"><tbody>{attachment_rows}</tbody></table>
      <p class="footer">Документ сформирован приложением Sandtower.</p>
    </body></html>"""

    printer = QPrinter(QPrinter.PrinterMode.HighResolution)
    printer.setOutputFormat(QPrinter.OutputFormat.PdfFormat)
    printer.setOutputFileName(path)
    printer.setPageSize(QPageSize(QPageSize.PageSizeId.A4))
    printer.setPageMargins(QMarginsF(16, 15, 16, 15), QPageLayout.Unit.Millimeter)

    font_family = "Arial"
    windows_arial = Path("C:/Windows/Fonts/arial.ttf")
    if windows_arial.exists():
        font_id = QFontDatabase.addApplicationFont(str(windows_arial))
        families = QFontDatabase.applicationFontFamilies(font_id) if font_id >= 0 else []
        if families:
            font_family = families[0]

    document = QTextDocument()
    document.setDefaultFont(QFont(font_family, 8.5))
    document.setHtml(html)
    document.print_(printer)
    if not Path(path).is_file() or Path(path).stat().st_size == 0:
        raise OSError("Qt не создал PDF-файл по выбранному пути")
