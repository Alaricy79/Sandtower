import json
from pathlib import Path

OUT_DIR = Path("sandtower/my_widgets/templates/trolleys")
if not OUT_DIR.exists():
    OUT_DIR = Path("my_widgets/templates/trolleys")
if not OUT_DIR.exists():
    OUT_DIR = Path("templates/trolleys")
OUT_DIR.mkdir(parents=True, exist_ok=True)

ns = "http://" + "www.w3.org/2000/svg"

svg_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="{ns}" viewBox="0 0 520 440" width="520" height="440">
  <rect width="520" height="440" fill="#ffffff"/>

  <!-- Рамка-заглушка -->
  <rect x="40" y="50" width="440" height="340" rx="12" ry="12"
        fill="#f6f8fa" stroke="#8c959f" stroke-width="2" stroke-dasharray="10, 6"/>

  <!-- Иконка чертежа / файла -->
  <g transform="translate(236, 125)">
    <rect x="0" y="0" width="48" height="60" rx="4" fill="#ffffff" stroke="#57606a" stroke-width="2"/>
    <line x1="10" y1="18" x2="38" y2="18" stroke="#8c959f" stroke-width="2"/>
    <line x1="10" y1="28" x2="38" y2="28" stroke="#8c959f" stroke-width="2"/>
    <line x1="10" y1="38" x2="28" y2="38" stroke="#8c959f" stroke-width="2"/>
  </g>

  <!-- Текст уведомления -->
  <text x="260" y="228" text-anchor="middle"
        font-family="Segoe UI, Arial, sans-serif" font-size="20" font-weight="700" fill="#1f2328">
    Токоподвод нестандартный
  </text>
  <text x="260" y="262" text-anchor="middle"
        font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="400" fill="#57606a">
    Приложите эскиз в раздел «Файлы»
  </text>
</svg>
'''

json_data = {
    "id": "custom_trolley",
    "title": "Нестандартный токоподвод (по эскизу)",
    "svg_file": "z_custom_trolley.svg",
    "fields": []
}

(OUT_DIR / "z_custom_trolley.svg").write_text(svg_content, encoding="utf-8")
(OUT_DIR / "z_custom_trolley.json").write_text(json.dumps(json_data, ensure_ascii=False, indent=2), encoding="utf-8")

print("Заглушка создана в:", (OUT_DIR / "z_custom_trolley.svg").resolve())
