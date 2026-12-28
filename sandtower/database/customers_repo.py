import json
from datetime import datetime
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional


class CustomersRepository:
    """Репозиторий для работы с таблицей юридических лиц / заказчиков в SQLite."""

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
                CREATE TABLE IF NOT EXISTS customers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL DEFAULT '',
                    ownership TEXT DEFAULT '',
                    files_json TEXT DEFAULT '[]',
                    created_at TEXT DEFAULT '',
                    updated_at TEXT DEFAULT ''
                )
            """)
            # Мягкая миграция недостающих колонок в существующей таблице customers
            cols = {row["name"] for row in conn.execute("PRAGMA table_info(customers)").fetchall()}
            if "ownership" not in cols:
                conn.execute("ALTER TABLE customers ADD COLUMN ownership TEXT DEFAULT ''")
            if "files_json" not in cols:
                conn.execute("ALTER TABLE customers ADD COLUMN files_json TEXT DEFAULT '[]'")
            if "updated_at" not in cols:
                conn.execute("ALTER TABLE customers ADD COLUMN updated_at TEXT DEFAULT ''")

    def create_draft_customer(self) -> int:
        """Создаёт черновик клиента при открытии пустой карточки и возвращает новый ID."""
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO customers (name, ownership) VALUES (?, ?)",
                ("Новый заказчик", "ООО"),
            )
            return int(cur.lastrowid)

    def get_customer(self, customer_id: int) -> Optional[Dict[str, Any]]:
        """Возвращает данные клиента по ID."""
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM customers WHERE id = ?", (customer_id,)).fetchone()
            if not row:
                return None
            data = dict(row)
            try:
                data["files"] = json.loads(data.get("files_json") or "[]")
            except json.JSONDecodeError:
                data["files"] = []
            return data

    def save_customer(self, customer_id: int, payload: Dict[str, Any]):
        """Сохраняет изменения по клиенту в SQLite."""
        now_str = datetime.now().isoformat(timespec="seconds")
        with self._connect() as conn:
            conn.execute(
                """
                UPDATE customers
                SET name = :name,
                    ownership = :ownership,
                    files_json = :files_json,
                    updated_at = :updated_at
                WHERE id = :id
                """,
                {
                    "id": customer_id,
                    "name": payload.get("name", ""),
                    "ownership": payload.get("ownership", ""),
                    "files_json": json.dumps(payload.get("files") or [], ensure_ascii=False),
                    "updated_at": now_str,
                },
            )

    def delete_customer(self, customer_id: int):
        """Удаляет запись клиента из БД."""
        with self._connect() as conn:
            conn.execute("DELETE FROM customers WHERE id = ?", (customer_id,))

    def list_customers(self) -> List[Dict[str, Any]]:
        """Возвращает список всех юр. лиц для таблицы выбора."""
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, ownership, name FROM customers ORDER BY id DESC"
            ).fetchall()
            return [dict(r) for r in rows]

    def clone_customer(self, source_customer_id: int) -> Optional[int]:
        """Создаёт копию выбранного клиента (без чужих файлов) и возвращает новый ID."""
        src = self.get_customer(source_customer_id)
        if not src:
            return None

        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO customers (name, ownership, files_json) VALUES (?, ?, ?)",
                (f"{src['name']} (копия)", src.get("ownership", ""), "[]"),
            )
            return int(cur.lastrowid)

    def get_customer_profile_tree(self, customer_id: int) -> Dict[str, List[Dict[str, Any]]]:
        """
        Возвращает дерево связей заказчика:
        - Тендеры (все тендеры этого заказчика)
        - Краны (все краны во всех тендерах этого заказчика)
        - Цеха (из shop_customers и цеха, куда идут краны этого заказчика)
        """
        result: Dict[str, List[Dict[str, Any]]] = {"cranes": [], "tenders": [], "shops": []}

        with self._connect() as conn:
            # 1. Тендеры заказчика
            tender_rows = conn.execute(
                "SELECT id, number, title FROM tenders WHERE customer_id = ? ORDER BY id DESC",
                (customer_id,),
            ).fetchall()
            result["tenders"] = [
                {
                    "id": r["id"],
                    "title": f"№{r['number']} — {r['title']}".strip(" №—") or f"Тендер #{r['id']}",
                }
                for r in tender_rows
            ]

            # 2. Краны заказчика (через его тендеры)
            crane_rows = conn.execute(
                """
                SELECT cr.id, cr.name, cr.capacity
                FROM cranes cr
                JOIN tenders t ON cr.tender_id = t.id
                WHERE t.customer_id = ?
                ORDER BY cr.id DESC
                """,
                (customer_id,),
            ).fetchall()
            result["cranes"] = [
                {
                    "id": r["id"],
                    "title": f"{r['name']} ({r['capacity']} т)" if r["capacity"] else (r["name"] or f"Кран #{r['id']}"),
                }
                for r in crane_rows
            ]

            # 3. Цеха заказчика (только те, по которым у этого заказчика есть тендеры или краны)
            shop_rows = conn.execute(
                """
                SELECT DISTINCT s.id, s.name, s.is_site
                FROM shops s
                LEFT JOIN tender_shops ts ON ts.shop_id = s.id
                LEFT JOIN cranes cr ON cr.shop_id = s.id
                JOIN tenders t ON t.id = COALESCE(ts.tender_id, cr.tender_id)
                WHERE t.customer_id = ?
                ORDER BY s.name
                """,
                (customer_id,),
            ).fetchall()
            result["shops"] = [
                {
                    "id": r["id"],
                    "title": f"{'Площадка' if r['is_site'] else 'Цех'}: {r['name']}",
                }
                for r in shop_rows
            ]

        return result
