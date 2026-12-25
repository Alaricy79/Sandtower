import json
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
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    updated_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """)
            # Мягкая миграция на случай, если таблица customers уже существовала ранее
            cols = {row["name"] for row in conn.execute("PRAGMA table_info(customers)").fetchall()}
            if "ownership" not in cols:
                conn.execute("ALTER TABLE customers ADD COLUMN ownership TEXT DEFAULT ''")
            if "files_json" not in cols:
                conn.execute("ALTER TABLE customers ADD COLUMN files_json TEXT DEFAULT '[]'")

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
        with self._connect() as conn:
            conn.execute(
                """
                UPDATE customers
                SET name = :name,
                    ownership = :ownership,
                    files_json = :files_json,
                    updated_at = CURRENT_TIMESTAMP
                WHERE id = :id
                """,
                {
                    "id": customer_id,
                    "name": payload.get("name", ""),
                    "ownership": payload.get("ownership", ""),
                    "files_json": json.dumps(payload.get("files") or [], ensure_ascii=False),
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
        Собирает данные для дерева 'Профиль' клиента (Краны, Тендеры, Цеха)
        в формате [{"id": int, "title": str}, ...].
        """
        result: Dict[str, List[Dict[str, Any]]] = {"cranes": [], "tenders": [], "shops": []}

        def get_columns(conn: sqlite3.Connection, table_name: str) -> List[str]:
            return [r["name"] for r in conn.execute(f"PRAGMA table_info({table_name})").fetchall()]

        def find_col(cols: List[str], candidates: tuple[str, ...]) -> Optional[str]:
            for c in candidates:
                if c in cols:
                    return c
            return None

        with self._connect() as conn:
            existing_tables = {
                row["name"]
                for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
            }

            try:
                t_shop_col = None
                if "tenders" in existing_tables:
                    t_cols = get_columns(conn, "tenders")
                    cust_fk = find_col(t_cols, ("customer_id", "legal_entity_id", "client_id", "customer"))
                    t_shop_col = find_col(t_cols, ("shop_id", "site_id", "workshop_id", "shop"))
                    if cust_fk:
                        rows = conn.execute(
                            f"SELECT * FROM tenders WHERE {cust_fk} = ?", (customer_id,)
                        ).fetchall()
                        result["tenders"] = [
                            {
                                "id": r["id"],
                                "title": str(dict(r).get("title") or dict(r).get("number") or f"Тендер #{r['id']}"),
                            }
                            for r in rows
                        ]

                if "cranes" in existing_tables:
                    c_cols = get_columns(conn, "cranes")
                    c_cust_fk = find_col(c_cols, ("customer_id", "legal_entity_id", "client_id"))
                    if c_cust_fk:
                        rows = conn.execute(
                            f"SELECT * FROM cranes WHERE {c_cust_fk} = ?", (customer_id,)
                        ).fetchall()
                        result["cranes"] = [
                            {
                                "id": r["id"],
                                "title": str(dict(r).get("name") or dict(r).get("model") or f"Кран #{r['id']}"),
                            }
                            for r in rows
                        ]
                    elif "tenders" in existing_tables and "tender_id" in c_cols:
                        t_cols = get_columns(conn, "tenders")
                        cust_fk = find_col(t_cols, ("customer_id", "legal_entity_id", "client_id"))
                        if cust_fk:
                            rows = conn.execute(
                                f"""
                                SELECT DISTINCT cr.* FROM cranes cr
                                JOIN tenders t ON cr.tender_id = t.id
                                WHERE t.{cust_fk} = ?
                                """,
                                (customer_id,),
                            ).fetchall()
                            result["cranes"] = [
                                {
                                    "id": r["id"],
                                    "title": str(dict(r).get("name") or dict(r).get("model") or f"Кран #{r['id']}"),
                                }
                                for r in rows
                            ]

                if "shops" in existing_tables:
                    s_cols = get_columns(conn, "shops")
                    s_cust_fk = find_col(s_cols, ("customer_id", "legal_entity_id", "client_id"))
                    if s_cust_fk:
                        rows = conn.execute(
                            f"SELECT * FROM shops WHERE {s_cust_fk} = ?", (customer_id,)
                        ).fetchall()
                        result["shops"] = [
                            {"id": r["id"], "title": str(dict(r).get("name") or f"Цех #{r['id']}")}
                            for r in rows
                        ]
                    elif "tenders" in existing_tables and t_shop_col:
                        t_cols = get_columns(conn, "tenders")
                        cust_fk = find_col(t_cols, ("customer_id", "legal_entity_id", "client_id"))
                        if cust_fk:
                            rows = conn.execute(
                                f"""
                                SELECT DISTINCT s.* FROM shops s
                                JOIN tenders t ON t.{t_shop_col} = s.id
                                WHERE t.{cust_fk} = ?
                                """,
                                (customer_id,),
                            ).fetchall()
                            result["shops"] = [
                                {"id": r["id"], "title": str(dict(r).get("name") or f"Цех #{r['id']}")}
                                for r in rows
                            ]

            except sqlite3.OperationalError as exc:
                print(f"[CustomersRepository] Предупреждение при чтении профиля клиента: {exc}")

        return result
