import json
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from database.db_schema import DEFAULT_DB_PATH, init_database


class TendersRepository:
    """Репозиторий для работы с таблицей тендеров и заявок в SQLite."""

    def __init__(self, db_path: str | Path = DEFAULT_DB_PATH):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        init_database(self.db_path)

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def _has_name_column(self, conn: sqlite3.Connection) -> bool:
        cols = {row["name"] for row in conn.execute("PRAGMA table_info(tenders)").fetchall()}
        return "name" in cols

    def create_draft_tender(self, customer_id: Optional[int] = None) -> int:
        """Создаёт черновик тендера при открытии пустой карточки и возвращает новый ID."""
        now_str = datetime.now().isoformat(timespec="seconds")
        today_str = datetime.now().strftime("%Y-%m-%d")
        default_title = "Новый тендер / заявка"

        with self._connect() as conn:
            if customer_id is None:
                row = conn.execute("SELECT id FROM customers ORDER BY id ASC LIMIT 1").fetchone()
                if row:
                    customer_id = int(row["id"])
                else:
                    cur_c = conn.execute(
                        "INSERT INTO customers (name, ownership, created_at, updated_at) VALUES (?, ?, ?, ?)",
                        ("Заказчик не указан", "ООО", now_str, now_str),
                    )
                    customer_id = int(cur_c.lastrowid)

            cols_info = conn.execute("PRAGMA table_info(tenders)").fetchall()
            existing_cols = {r["name"]: r for r in cols_info}

            insert_data: Dict[str, Any] = {
                "customer_id": customer_id,
                "title": default_title,
                "tender_date": today_str,
                "created_at": now_str,
                "updated_at": now_str,
            }
            if "name" in existing_cols:
                insert_data["name"] = default_title

            # Подстраховка от любых старых обязательных колонок (например, workshop_id NOT NULL)
            if "workshop_id" in existing_cols and existing_cols["workshop_id"]["notnull"]:
                shop_row = conn.execute("SELECT id FROM shops ORDER BY id ASC LIMIT 1").fetchone()
                if shop_row:
                    insert_data["workshop_id"] = int(shop_row["id"])
                else:
                    cur_s = conn.execute(
                        "INSERT INTO shops (name, is_site, created_at, updated_at) VALUES (?, ?, ?, ?)",
                        ("Цех по умолчанию", 0, now_str, now_str),
                    )
                    insert_data["workshop_id"] = int(cur_s.lastrowid)

            cols_sql = ", ".join(insert_data.keys())
            placeholders_sql = ", ".join("?" for _ in insert_data)
            cur = conn.execute(
                f"INSERT INTO tenders ({cols_sql}) VALUES ({placeholders_sql})",
                tuple(insert_data.values()),
            )
            return int(cur.lastrowid)



    def get_tender(self, tender_id: int) -> Optional[Dict[str, Any]]:
        """Возвращает данные тендера по ID."""
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM tenders WHERE id = ?", (tender_id,)).fetchone()
            if not row:
                return None
            data = dict(row)
            try:
                data["files"] = json.loads(data.get("files_json") or "[]")
            except json.JSONDecodeError:
                data["files"] = []
            return data

    def save_tender(self, tender_id: int, payload: Dict[str, Any]):
        """Сохраняет изменения по тендеру в SQLite."""
        now_str = datetime.now().isoformat(timespec="seconds")
        title = payload.get("title", "")

        with self._connect() as conn:
            if self._has_name_column(conn):
                conn.execute(
                    """
                    UPDATE tenders
                    SET name = :title,
                        title = :title,
                        tender_date = :tender_date,
                        files_json = :files_json,
                        updated_at = :updated_at
                    WHERE id = :id
                    """,
                    {
                        "id": tender_id,
                        "title": title,
                        "tender_date": payload.get("tender_date", ""),
                        "files_json": json.dumps(payload.get("files") or [], ensure_ascii=False),
                        "updated_at": now_str,
                    },
                )
            else:
                conn.execute(
                    """
                    UPDATE tenders
                    SET title = :title,
                        tender_date = :tender_date,
                        files_json = :files_json,
                        updated_at = :updated_at
                    WHERE id = :id
                    """,
                    {
                        "id": tender_id,
                        "title": title,
                        "tender_date": payload.get("tender_date", ""),
                        "files_json": json.dumps(payload.get("files") or [], ensure_ascii=False),
                        "updated_at": now_str,
                    },
                )

    def delete_tender(self, tender_id: int):
        """Удаляет запись тендера из БД."""
        with self._connect() as conn:
            conn.execute("DELETE FROM tenders WHERE id = ?", (tender_id,))

    def list_tenders(self) -> List[Dict[str, Any]]:
        """Возвращает список всех тендеров вместе с именем заказчика для таблицы выбора."""
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT t.id, t.title, t.tender_date, c.ownership, c.name AS customer_name
                FROM tenders t
                LEFT JOIN customers c ON t.customer_id = c.id
                ORDER BY t.id DESC
                """
            ).fetchall()
            result = []
            for r in rows:
                item = dict(r)
                cust_name = item.get("customer_name") or ""
                ownership = item.get("ownership") or ""
                item["customer_display"] = f"{ownership} «{cust_name}»".strip() if cust_name else "— не задан —"
                result.append(item)
            return result

    def clone_tender(self, source_tender_id: int) -> Optional[int]:
        """Создаёт копию выбранного тендера (с тем же заказчиком, но без чужих файлов)."""
        src = self.get_tender(source_tender_id)
        if not src:
            return None

        now_str = datetime.now().isoformat(timespec="seconds")
        base_title = src.get("title") or src.get("name") or f"Тендер #{source_tender_id}"
        copy_title = f"{base_title} (копия)".strip()

        with self._connect() as conn:
            if self._has_name_column(conn):
                cur = conn.execute(
                    """
                    INSERT INTO tenders (customer_id, number, name, title, tender_date, status, files_json, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        src.get("customer_id"),
                        src.get("number", ""),
                        copy_title,
                        copy_title,
                        src.get("tender_date", ""),
                        src.get("status", "Новый"),
                        "[]",
                        now_str,
                        now_str,
                    ),
                )
            else:
                cur = conn.execute(
                    """
                    INSERT INTO tenders (customer_id, number, title, tender_date, status, files_json, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        src.get("customer_id"),
                        src.get("number", ""),
                        copy_title,
                        src.get("tender_date", ""),
                        src.get("status", "Новый"),
                        "[]",
                        now_str,
                        now_str,
                    ),
                )
            return int(cur.lastrowid)

    def set_customer(self, tender_id: int, customer_id: int):
        """Привязывает единственного заказчика к тендеру (связь 1:N)."""
        now_str = datetime.now().isoformat(timespec="seconds")
        with self._connect() as conn:
            conn.execute(
                "UPDATE tenders SET customer_id = ?, updated_at = ? WHERE id = ?",
                (customer_id, now_str, tender_id),
            )

    def get_tender_profile_tree(self, tender_id: int) -> Dict[str, List[Dict[str, Any]]]:
        """
        Собирает дерево связей тендера:
        - Заказчик (1 запись или пусто)
        - Краны (все краны этого тендера)
        - Цеха (цеха, в которые идут краны этого тендера)
        """
        result: Dict[str, List[Dict[str, Any]]] = {"customer": [], "cranes": [], "shops": []}

        with self._connect() as conn:
            # 1. Заказчик тендера
            cust_rows = conn.execute(
                """
                SELECT c.id, c.ownership, c.name
                FROM customers c
                JOIN tenders t ON t.customer_id = c.id
                WHERE t.id = ?
                """,
                (tender_id,),
            ).fetchall()
            result["customer"] = [
                {
                    "id": r["id"],
                    "title": f"{r['ownership']} «{r['name']}»".strip() if r["ownership"] else r["name"],
                }
                for r in cust_rows
            ]

            # 2. Краны в этом тендере
            crane_rows = conn.execute(
                "SELECT id, name, capacity FROM cranes WHERE tender_id = ? ORDER BY id DESC",
                (tender_id,),
            ).fetchall()
            result["cranes"] = [
                {
                    "id": r["id"],
                    "title": f"{r['name']} ({r['capacity']} т)" if r["capacity"] else (r["name"] or f"Кран #{r['id']}"),
                }
                for r in crane_rows
            ]

            # 3. Цеха (привязанные напрямую к тендеру и/или через краны)
            shop_rows = conn.execute(
                """
                SELECT DISTINCT s.id, s.name, s.is_site
                FROM shops s
                LEFT JOIN tender_shops ts ON ts.shop_id = s.id
                LEFT JOIN cranes cr ON cr.shop_id = s.id
                WHERE ts.tender_id = ? OR cr.tender_id = ?
                ORDER BY s.name
                """,
                (tender_id, tender_id),
            ).fetchall()
            result["shops"] = [
                {
                    "id": r["id"],
                    "title": f"{'Площадка' if r['is_site'] else 'Цех'}: {r['name']}",
                }
                for r in shop_rows
            ]
        return result

    def link_shop(self, tender_id: int, shop_id: int):
        """Привязывает цех к тендеру (и автоматически связывает цех с заказчиком тендера)."""
        with self._connect() as conn:
            conn.execute(
                "INSERT OR IGNORE INTO tender_shops (tender_id, shop_id) VALUES (?, ?)",
                (tender_id, shop_id),
            )
            row = conn.execute("SELECT customer_id FROM tenders WHERE id = ?", (tender_id,)).fetchone()
            if row and row["customer_id"]:
                conn.execute(
                    "INSERT OR IGNORE INTO shop_customers (shop_id, customer_id) VALUES (?, ?)",
                    (shop_id, int(row["customer_id"])),
                )
