import json
from pathlib import Path

# Путь к папке с шаблонами (при необходимости поправь на свой)
OUT_DIR = Path("sandtower/my_widgets/templates/trolleys")
if not OUT_DIR.exists():
    OUT_DIR = Path("my_widgets/templates/trolleys")
if not OUT_DIR.exists():
    OUT_DIR = Path("templates/trolleys")
OUT_DIR.mkdir(parents=True, exist_ok=True)

ns = "http://" + "www.w3.org/2000/svg"

# Геометрия:
# Ось рельса: X = 395, верх головки рельса: Y = 100
# Ось подвеса шинопровода: X = 230
# Низ короба шинопровода: Y = 335
svg_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="{ns}" viewBox="0 0 520 440" width="520" height="440">
  <defs>
    <marker id="arrow-left" viewBox="0 0 10 6" refX="0" refY="3" markerWidth="10" markerHeight="6" orient="0">
      <path d="M 10 0 L 0 3 L 10 6 z" fill="#222222"/>
    </marker>
    <marker id="arrow-right" viewBox="0 0 10 6" refX="10" refY="3" markerWidth="10" markerHeight="6" orient="0">
      <path d="M 0 0 L 10 3 L 0 6 z" fill="#222222"/>
    </marker>
    <marker id="arrow-up" viewBox="0 0 6 10" refX="3" refY="0" markerWidth="6" markerHeight="10" orient="0">
      <path d="M 0 10 L 3 0 L 6 10 z" fill="#222222"/>
    </marker>
    <marker id="arrow-down" viewBox="0 0 6 10" refX="3" refY="10" markerWidth="6" markerHeight="10" orient="0">
      <path d="M 0 0 L 3 10 L 6 0 z" fill="#222222"/>
    </marker>
  </defs>

  <rect width="520" height="440" fill="#ffffff"/>

  <!-- ================= ПОДКРАНОВАЯ БАЛКА И РЕЛЬС ================= -->
  <rect x="330" y="165" width="130" height="10" fill="#e6ebf1" stroke="#1f2328" stroke-width="1.8"/>
  <rect x="330" y="395" width="130" height="10" fill="#e6ebf1" stroke="#1f2328" stroke-width="1.8"/>
  <rect x="389" y="175" width="12" height="220" fill="#e6ebf1" stroke="#1f2328" stroke-width="1.8"/>
  <line x1="342" y1="175" x2="342" y2="395" stroke="#1f2328" stroke-width="1.3"/>
  <line x1="448" y1="175" x2="448" y2="395" stroke="#1f2328" stroke-width="1.3"/>
  <path d="M 374 175 Q 374 190 389 190" fill="none" stroke="#1f2328" stroke-width="1.3"/>
  <path d="M 416 175 Q 416 190 401 190" fill="none" stroke="#1f2328" stroke-width="1.3"/>
  <path d="M 374 395 Q 374 380 389 380" fill="none" stroke="#1f2328" stroke-width="1.3"/>
  <path d="M 416 395 Q 416 380 401 380" fill="none" stroke="#1f2328" stroke-width="1.3"/>

  <path d="M 371 165 L 371 159 L 388 155 L 388 124 C 376 122, 375 100, 395 100 C 415 100, 414 122, 402 124 L 402 155 L 419 159 L 419 165 Z"
        fill="#cfd8e3" stroke="#1f2328" stroke-width="1.8" stroke-linejoin="round"/>

  <!-- ================= КРОНШТЕЙН И ШИНОПРОВОД В ПЛАСТИКОВОМ КОРПУСЕ ================= -->
  <!-- Горизонтальная консоль кронштейна от стенки балки (X=389) влево -->
  <rect x="195" y="228" width="194" height="12" fill="#d0d7de" stroke="#1f2328" stroke-width="1.8"/>

  <!-- Подвес / шпилька держателя по оси X = 230 -->
  <rect x="226" y="218" width="8" height="32" fill="#8c959f" stroke="#1f2328" stroke-width="1.6"/>

  <!-- Пластиковый корпус шинопровода с прорезью снизу (центр X = 230, верх Y = 250, низ Y = 335) -->
  <path d="M 192 250
           L 268 250
           L 268 335
           L 242 335
           L 242 327
           L 260 327
           L 260 258
           L 200 258
           L 200 327
           L 218 327
           L 218 335
           L 192 335 Z"
        fill="#e6ebf1" stroke="#1f2328" stroke-width="1.8" stroke-linejoin="round"/>

  <!-- ================= ОСЕВЫЕ И ВЫНОСНЫЕ ЛИНИИ ================= -->
  <!-- Ось рельса (штрих-пунктир) -->
  <line x1="395" y1="45" x2="395" y2="420" stroke="#d1242f" stroke-width="1.2" stroke-dasharray="14, 4, 2, 4"/>

  <!-- Выносная вертикальная от оси подвеса шинопровода вверх -->
  <line x1="230" y1="215" x2="230" y2="45" stroke="#444444" stroke-width="1.1"/>

  <!-- Выносная горизонтальная от головки рельса влево -->
  <line x1="395" y1="100" x2="105" y2="100" stroke="#444444" stroke-width="1.1"/>

  <!-- Выносная горизонтальная от низа корпуса шинопровода влево -->
  <line x1="190" y1="335" x2="105" y2="335" stroke="#444444" stroke-width="1.1"/>

  <!-- ================= РАЗМЕРНЫЕ ЛИНИИ ================= -->
  <!-- 1. Горизонтальный размер: ось рельса <-> ось шинопровода -->
  <line x1="231" y1="58" x2="394" y2="58" stroke="#222222" stroke-width="1.3"
        marker-start="url(#arrow-left)" marker-end="url(#arrow-right)"/>

  <!-- 2. Вертикальный размер: головка рельса <-> низ шинопровода -->
  <line x1="120" y1="101" x2="120" y2="334" stroke="#222222" stroke-width="1.3"
        marker-start="url(#arrow-up)" marker-end="url(#arrow-down)"/>
</svg>
'''

json_data = {
    "id": "enclosed_busbar",
    "title": "Шинопровод в пластиковом корпусе",
    "svg_file": "enclosed_busbar.svg",
    "fields": [
        {
            "key": "dist_to_rail",
            "label": "От оси рельса до оси шинопровода",
            "x": 312,
            "y": 38,
            "default": 500,
            "unit": "мм"
        },
        {
            "key": "depth_bottom",
            "label": "От головки рельса до низа шинопровода",
            "x": 75,
            "y": 218,
            "default": 550,
            "unit": "мм"
        }
    ]
}

(OUT_DIR / "enclosed_busbar.svg").write_text(svg_content, encoding="utf-8")
(OUT_DIR / "enclosed_busbar.json").write_text(json.dumps(json_data, ensure_ascii=False, indent=2), encoding="utf-8")

print("Шаблон шинопровода создан в:", (OUT_DIR / "enclosed_busbar.svg").resolve())
