import json
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional


class ShopsRepository:
    """Репозиторий для работы с таблицей цехов и площадок в SQLite."""

    def __init__(self, db_path: str | Path = "data/sandtower.db"):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_tables()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_tables(self):
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS shops (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL DEFAULT '',
                    is_site INTEGER NOT NULL DEFAULT 0,
                    span REAL DEFAULT 0.0,
                    rail_length REAL DEFAULT 0.0,
                    rail_level REAL DEFAULT 0.0,
                    rail_type TEXT DEFAULT '',
                    climate_zone TEXT DEFAULT '',
                    temperature_range TEXT DEFAULT '',
                    current_type TEXT DEFAULT '',
                    feeding_scheme_id TEXT DEFAULT '',
                    feeding_params_json TEXT DEFAULT '{}',
                    files_json TEXT DEFAULT '[]',
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    updated_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """)
            # Мягкая миграция: добавляем колонку current_type, если таблица была создана раньше
            cols = {row["name"] for row in conn.execute("PRAGMA table_info(shops)").fetchall()}
            if "current_type" not in cols:
                conn.execute("ALTER TABLE shops ADD COLUMN current_type TEXT DEFAULT ''")

    def create_draft_shop(self) -> int:
        """Создаёт пустую запись цеха при открытии карточки по команде 'Создать' и возвращает новый ID."""
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO shops (name, is_site) VALUES (?, ?)",
                ("Новый цех", 0),
            )
            return int(cur.lastrowid)

    def get_shop(self, shop_id: int) -> Optional[Dict[str, Any]]:
        """Возвращает данные цеха по ID в виде словаря."""
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM shops WHERE id = ?", (shop_id,)).fetchone()
            if not row:
                return None
            data = dict(row)

            try:
                raw_feeding = json.loads(data.get("feeding_params_json") or "{}")
            except json.JSONDecodeError:
                raw_feeding = {}

            # Поддерживаем и полный формат {"scheme_id": ..., "svg_file": ..., "params": {...}},
            # и плоский словарь параметров {"dist_to_rail": 500, ...}
            if isinstance(raw_feeding, dict) and "params" in raw_feeding:
                data["feeding_data"] = {
                    "scheme_id": raw_feeding.get("scheme_id") or data.get("feeding_scheme_id"),
                    "svg_file": raw_feeding.get("svg_file"),
                    "params": raw_feeding.get("params") or {},
                }
            else:
                data["feeding_data"] = {
                    "scheme_id": data.get("feeding_scheme_id"),
                    "svg_file": None,
                    "params": raw_feeding if isinstance(raw_feeding, dict) else {},
                }

            try:
                data["files"] = json.loads(data.get("files_json") or "[]")
            except json.JSONDecodeError:
                data["files"] = []
            return data

    def save_shop(self, shop_id: int, payload: Dict[str, Any]):
        """Обновляет все поля цеха в БД."""
        feeding_data = payload.get("feeding_data") or {
            "scheme_id": payload.get("feeding_scheme_id"),
            "svg_file": payload.get("feeding_svg_file"),
            "params": payload.get("feeding_params") or {},
        }

        with self._connect() as conn:
            conn.execute(
                """
                UPDATE shops
                SET name = :name,
                    is_site = :is_site,
                    span = :span,
                    rail_length = :rail_length,
                    rail_level = :rail_level,
                    rail_type = :rail_type,
                    climate_zone = :climate_zone,
                    temperature_range = :temperature_range,
                    current_type = :current_type,
                    feeding_scheme_id = :feeding_scheme_id,
                    feeding_params_json = :feeding_params_json,
                    files_json = :files_json,
                    updated_at = CURRENT_TIMESTAMP
                WHERE id = :id
                """,
                {
                    "id": shop_id,
                    "name": payload.get("name", ""),
                    "is_site": 1 if payload.get("is_site") else 0,
                    "span": float(payload.get("span", 0.0)),
                    "rail_length": float(payload.get("rail_length", 0.0)),
                    "rail_level": float(payload.get("rail_level", 0.0)),
                    "rail_type": payload.get("rail_type", ""),
                    "climate_zone": payload.get("climate_zone", ""),
                    "temperature_range": payload.get("temperature_range", ""),
                    "current_type": payload.get("current_type", ""),
                    "feeding_scheme_id": feeding_data.get("scheme_id") or "",
                    "feeding_params_json": json.dumps(feeding_data, ensure_ascii=False),
                    "files_json": json.dumps(payload.get("files") or [], ensure_ascii=False),
                },
            )

    def delete_shop(self, shop_id: int):
        """Удаляет запись цеха из БД."""
        with self._connect() as conn:
            conn.execute("DELETE FROM shops WHERE id = ?", (shop_id,))

    def get_shop_profile_tree(self, shop_id: int) -> Dict[str, List[str]]:
            """
            Собирает данные для дерева 'Профиль' (Тендеры, Заказчики, Краны).
            Безопасно проверяет структуру существующих таблиц и не падает, если схема отличается.
            """
            result = {"tenders": [], "customers": [], "cranes": []}

            def get_columns(conn: sqlite3.Connection, table_name: str) -> List[str]:
                rows = conn.execute(f"PRAGMA table_info({table_name})").fetchall()
                return [r["name"] for r in rows]

            def find_shop_fk(cols: List[str]) -> Optional[str]:
                for candidate in ("shop_id", "site_id", "workshop_id", "shop"):
                    if candidate in cols:
                        return candidate
                return None

            with self._connect() as conn:
                existing_tables = {
                    row["name"]
                    for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
                }

                try:
                    if "tenders" in existing_tables:
                        t_cols = get_columns(conn, "tenders")
                        fk_col = find_shop_fk(t_cols)
                        if fk_col:
                            rows = conn.execute(
                                f"SELECT * FROM tenders WHERE {fk_col} = ?", (shop_id,)
                            ).fetchall()
                            result["tenders"] = [
                                str(dict(r).get("title") or dict(r).get("number") or f"Тендер #{r['id']}")
                                for r in rows
                            ]
                        else:
                            print(f"[ShopsRepository] В таблице tenders нет колонки связи с цехом. Колонки: {t_cols}")

                    if "customers" in existing_tables and "tenders" in existing_tables:
                        t_cols = get_columns(conn, "tenders")
                        fk_col = find_shop_fk(t_cols)
                        if fk_col and "customer_id" in t_cols:
                            rows = conn.execute(
                                f"""
                                SELECT DISTINCT c.* FROM customers c
                                JOIN tenders t ON t.customer_id = c.id
                                WHERE t.{fk_col} = ?
                                """,
                                (shop_id,),
                            ).fetchall()
                            result["customers"] = [
                                str(dict(r).get("name") or f"Заказчик #{r['id']}") for r in rows
                            ]

                    if "cranes" in existing_tables:
                        c_cols = get_columns(conn, "cranes")
                        fk_col = find_shop_fk(c_cols)
                        if fk_col:
                            rows = conn.execute(
                                f"SELECT * FROM cranes WHERE {fk_col} = ?", (shop_id,)
                            ).fetchall()
                            result["cranes"] = [
                                str(dict(r).get("name") or dict(r).get("model") or f"Кран #{r['id']}")
                                for r in rows
                            ]
                        else:
                            print(f"[ShopsRepository] В таблице cranes нет колонки связи с цехом. Колонки: {c_cols}")

                except sqlite3.OperationalError as exc:
                    print(f"[ShopsRepository] Предупреждение при чтении профиля цеха: {exc}")

            return result

    def list_shops(self) -> List[Dict[str, Any]]:
        """Возвращает список всех цехов и площадок для таблицы выбора."""
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT id, name, is_site, span, rail_length, rail_type, climate_zone, current_type
                FROM shops
                ORDER BY id DESC
                """
            ).fetchall()
            result = []
            for r in rows:
                item = dict(r)
                item["kind"] = "Площадка" if item.get("is_site") else "Цех"
                result.append(item)
            return result

    def clone_shop(self, source_shop_id: int) -> Optional[int]:
        """Создаёт копию выбранного цеха (без чужих файлов) и возвращает ID новой записи."""
        src = self.get_shop(source_shop_id)
        if not src:
            return None

        with self._connect() as conn:
            cur = conn.execute(
                """
                INSERT INTO shops (
                    name, is_site, span, rail_length, rail_level,
                    rail_type, climate_zone, temperature_range, current_type,
                    feeding_scheme_id, feeding_params_json, files_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    f"{src['name']} (копия)",
                    src.get("is_site", 0),
                    src.get("span", 0.0),
                    src.get("rail_length", 0.0),
                    src.get("rail_level", 0.0),
                    src.get("rail_type", ""),
                    src.get("climate_zone", ""),
                    src.get("temperature_range", ""),
                    src.get("current_type", ""),
                    src.get("feeding_scheme_id", ""),
                    src.get("feeding_params_json", "{}"),
                    "[]",
                ),
            )
            return int(cur.lastrowid)
