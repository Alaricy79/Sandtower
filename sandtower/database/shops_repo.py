import json
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from database.db_schema import DEFAULT_DB_PATH, init_database


class ShopsRepository:
    """Репозиторий для работы с таблицей цехов и площадок в SQLite."""

    def __init__(self, db_path: str | Path = DEFAULT_DB_PATH):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        init_database(self.db_path)

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def create_draft_shop(self) -> int:
        """Создаёт пустую запись цеха при открытии карточки по команде 'Создать' и возвращает новый ID."""
        now_str = datetime.now().isoformat(timespec="seconds")
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO shops (name, is_site, created_at, updated_at) VALUES (?, ?, ?, ?)",
                ("Новый цех", 0, now_str, now_str),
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
        now_str = datetime.now().isoformat(timespec="seconds")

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
                    updated_at = :updated_at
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
                    "updated_at": now_str,
                },
            )

    def delete_shop(self, shop_id: int):
        """Удаляет запись цеха из БД."""
        with self._connect() as conn:
            conn.execute("DELETE FROM shops WHERE id = ?", (shop_id,))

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

        now_str = datetime.now().isoformat(timespec="seconds")
        with self._connect() as conn:
            cur = conn.execute(
                """
                INSERT INTO shops (
                    name, is_site, span, rail_length, rail_level,
                    rail_type, climate_zone, temperature_range, current_type,
                    feeding_scheme_id, feeding_params_json, files_json,
                    created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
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
                    now_str,
                    now_str,
                ),
            )
            return int(cur.lastrowid)

    def link_customer(self, shop_id: int, customer_id: int):
        """Связывает цех и заказчика (многие-ко-многим)."""
        with self._connect() as conn:
            conn.execute(
                "INSERT OR IGNORE INTO shop_customers (shop_id, customer_id) VALUES (?, ?)",
                (shop_id, customer_id),
            )

    def get_shop_profile_tree(self, shop_id: int) -> Dict[str, List[Dict[str, Any]]]:
        """
        Возвращает дерево связей цеха:
        - Заказчики (из shop_customers и через тендеры/краны этого цеха)
        - Тендеры (привязанные к цеху в tender_shops и/или через краны)
        - Краны (установленные/разыгрываемые в этот цех)
        """
        result: Dict[str, List[Dict[str, Any]]] = {"tenders": [], "customers": [], "cranes": []}

        with self._connect() as conn:
            # 1. Краны в этом цехе
            crane_rows = conn.execute(
                "SELECT id, name, capacity FROM cranes WHERE shop_id = ? ORDER BY id DESC",
                (shop_id,),
            ).fetchall()
            result["cranes"] = [
                {
                    "id": r["id"],
                    "title": f"{r['name']} ({r['capacity']} т)" if r["capacity"] else (r["name"] or f"Кран #{r['id']}"),
                }
                for r in crane_rows
            ]

            # 2. Тендеры (из прямой привязки tender_shops и/или через краны)
            t_cols = {r["name"] for r in conn.execute("PRAGMA table_info(tenders)").fetchall()}
            title_sql = "COALESCE(NULLIF(t.title, ''), t.name)" if "name" in t_cols else "t.title"

            tender_rows = conn.execute(
                f"""
                SELECT DISTINCT t.id, t.number, {title_sql} AS title
                FROM tenders t
                LEFT JOIN tender_shops ts ON ts.tender_id = t.id
                LEFT JOIN cranes cr ON cr.tender_id = t.id
                WHERE ts.shop_id = ? OR cr.shop_id = ?
                ORDER BY t.id DESC
                """,
                (shop_id, shop_id),
            ).fetchall()
            result["tenders"] = [
                {
                    "id": r["id"],
                    "title": f"№{r['number']} — {r['title']}".strip(" №—") or f"Тендер #{r['id']}",
                }
                for r in tender_rows
            ]

            # 3. Заказчики (только те, у которых есть активные тендеры или краны на этот цех)
            cust_rows = conn.execute(
                """
                SELECT DISTINCT c.id, c.ownership, c.name
                FROM customers c
                JOIN tenders t ON t.customer_id = c.id
                LEFT JOIN tender_shops ts ON ts.tender_id = t.id
                LEFT JOIN cranes cr ON cr.tender_id = t.id
                WHERE ts.shop_id = ? OR cr.shop_id = ?
                ORDER BY c.name
                """,
                (shop_id, shop_id),
            ).fetchall()
            result["customers"] = [
                {
                    "id": r["id"],
                    "title": f"{r['ownership']} «{r['name']}»".strip() if r["ownership"] else r["name"],
                }
                for r in cust_rows
            ]

        return result
