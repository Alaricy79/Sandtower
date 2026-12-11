"""SQLite-хранилище кранов с колонками для фильтрации и поиска."""

from __future__ import annotations

import json
import sqlite3
from contextlib import closing
from pathlib import Path
from typing import Any


BASE_FIELDS = {
    "cap": "REAL",
    "aux_cap": "REAL",
    "mod": "INTEGER",
    "span": "REAL",
    "height": "REAL",
    "aux_height": "REAL",
    "hoist_speed": "REAL",
    "aux_hoist_speed": "REAL",
    "bridge_speed": "REAL",
    "trolley_speed": "REAL",
    "bridge_mod": "INTEGER",
    "trolley_mod": "INTEGER",
    "aux_mod": "INTEGER",
    "cap_mode": "INTEGER",
    "has_aux_hoist": "INTEGER",
    "speed_unit": "TEXT",
}

DETAIL_FIELDS = {
    "qnt_bridge_wheel": "INTEGER",
    "qnt_bridge_drive": "INTEGER",
    "n_ropes": "INTEGER",
    "n_drum": "INTEGER",
    "qnt_drums": "INTEGER",
    "qnt_red": "INTEGER",
    "qnt_mot": "INTEGER",
    "qnt_brake": "INTEGER",
    "qnt_hooks": "INTEGER",
    "drum_diam": "INTEGER",
    "gripperty": "INTEGER",
    "aux_n_ropes": "INTEGER",
    "aux_n_drum": "INTEGER",
    "aux_qnt_drums": "INTEGER",
    "aux_qnt_red": "INTEGER",
    "aux_qnt_mot": "INTEGER",
    "aux_qnt_brake": "INTEGER",
    "aux_qnt_hooks": "INTEGER",
    "aux_drum_diam": "INTEGER",
    "aux_gripperty": "INTEGER",
    "is_aux_trolley": "INTEGER",
    "aux_trolley_speed": "REAL",
    "aux_qnt_trolley_wheel": "INTEGER",
    "aux_qnt_trolley_drive": "INTEGER",
    "aux_trolley_mod": "INTEGER",
    "qnt_trolley_wheel": "INTEGER",
    "qnt_trolley_drive": "INTEGER",
    "trolley_rail": "TEXT",
    "std_hook": "TEXT",
    "std_rope": "TEXT",
    "std_hoist_red": "TEXT",
    "std_hoist_mot": "TEXT",
    "std_hoist_brake": "TEXT",
    "aux_std_hook": "TEXT",
    "aux_std_rope": "TEXT",
    "aux_std_hoist_red": "TEXT",
    "aux_std_hoist_mot": "TEXT",
    "aux_std_hoist_brake": "TEXT",
    "std_bridge_red": "TEXT",
    "std_bridge_mot": "TEXT",
}

FILTER_FIELDS = {**BASE_FIELDS, **DETAIL_FIELDS}


def _json_default(value: Any):
    if hasattr(value, "item"):
        return value.item()
    raise TypeError(f"Значение типа {type(value).__name__} нельзя сохранить в JSON")


def _db_value(field: str, value: Any):
    if field in {"gripperty", "aux_gripperty", "is_aux_trolley", "has_aux_hoist"}:
        return None if value is None else int(bool(value))
    if isinstance(value, dict):
        return value.get("name")
    return value


class DatabaseManager:
    """Создаёт схему, мигрирует прежние записи и сохраняет краны."""

    def __init__(self, database_path: str | Path | None = None):
        self.database_path = Path(database_path) if database_path else (
            Path(__file__).resolve().parents[1] / "data" / "sandtower.db"
        )
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    def connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database_path)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    @staticmethod
    def _columns_sql(fields: dict[str, str]) -> str:
        return ",\n".join(f'"{name}" {kind}' for name, kind in fields.items())

    def initialize(self) -> None:
        with closing(self.connect()) as connection:
            with connection:
                connection.executescript(
                    f"""
                    CREATE TABLE IF NOT EXISTS cranes (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        customer_id INTEGER,
                        workshop_id INTEGER,
                        tender_id INTEGER,
                        form_data_json TEXT NOT NULL DEFAULT '{{}}',
                        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                        updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                        {self._columns_sql(BASE_FIELDS)}
                    );

                    CREATE TABLE IF NOT EXISTS crane_details (
                        crane_id INTEGER PRIMARY KEY,
                        {self._columns_sql(DETAIL_FIELDS)},
                        FOREIGN KEY (crane_id) REFERENCES cranes(id) ON DELETE CASCADE
                    );

                    CREATE TABLE IF NOT EXISTS crane_files (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        crane_id INTEGER NOT NULL,
                        file_path TEXT NOT NULL,
                        file_name TEXT NOT NULL,
                        FOREIGN KEY (crane_id) REFERENCES cranes(id) ON DELETE CASCADE,
                        UNIQUE (crane_id, file_path)
                    );
                    """
                )
                self._migrate_base_columns(connection)
                self._migrate_existing_records(connection)

    @staticmethod
    def _migrate_base_columns(connection: sqlite3.Connection) -> None:
        existing = {row[1] for row in connection.execute("PRAGMA table_info(cranes)")}
        for name, kind in BASE_FIELDS.items():
            if name not in existing:
                connection.execute(f'ALTER TABLE cranes ADD COLUMN "{name}" {kind}')

    def _migrate_existing_records(self, connection: sqlite3.Connection) -> None:
        for row in connection.execute("SELECT id, form_data_json FROM cranes"):
            try:
                data = json.loads(row["form_data_json"] or "{}")
            except (TypeError, json.JSONDecodeError):
                data = {}
            state = data.get("_form_state", {})
            self._write_parameter_rows(connection, row["id"], data, state)

    def _write_parameter_rows(
        self,
        connection: sqlite3.Connection,
        crane_id: int,
        data: dict,
        state: dict,
    ) -> None:
        base_values = {field: _db_value(field, data.get(field)) for field in BASE_FIELDS}
        base_values["has_aux_hoist"] = int(bool(state.get("has_aux_hoist")))
        base_values["speed_unit"] = state.get("speed_unit", "м/мин")
        assignments = ", ".join(f'"{field}" = ?' for field in BASE_FIELDS)
        connection.execute(
            f"UPDATE cranes SET {assignments} WHERE id = ?",
            [*base_values.values(), crane_id],
        )

        detail_values = {field: _db_value(field, data.get(field)) for field in DETAIL_FIELDS}
        names = ", ".join(f'"{field}"' for field in DETAIL_FIELDS)
        placeholders = ", ".join("?" for _ in range(len(DETAIL_FIELDS) + 1))
        updates = ", ".join(f'"{field}" = excluded."{field}"' for field in DETAIL_FIELDS)
        connection.execute(
            f"INSERT INTO crane_details (crane_id, {names}) VALUES ({placeholders}) "
            f"ON CONFLICT(crane_id) DO UPDATE SET {updates}",
            [crane_id, *detail_values.values()],
        )

    def save_crane(
        self,
        name: str,
        form_data: dict,
        file_paths: list[str],
        crane_id: int | None = None,
        customer_id: int | None = None,
        workshop_id: int | None = None,
        tender_id: int | None = None,
    ) -> int:
        serialized = json.dumps(form_data, ensure_ascii=False, default=_json_default)
        state = form_data.get("_form_state", {})
        with closing(self.connect()) as connection:
            with connection:
                if crane_id is None:
                    cursor = connection.execute(
                        """INSERT INTO cranes
                           (name, customer_id, workshop_id, tender_id, form_data_json)
                           VALUES (?, ?, ?, ?, ?)""",
                        (name, customer_id, workshop_id, tender_id, serialized),
                    )
                    crane_id = int(cursor.lastrowid)
                else:
                    cursor = connection.execute(
                        """UPDATE cranes SET name = ?, customer_id = ?, workshop_id = ?,
                           tender_id = ?, form_data_json = ?, updated_at = CURRENT_TIMESTAMP
                           WHERE id = ?""",
                        (name, customer_id, workshop_id, tender_id, serialized, crane_id),
                    )
                    if cursor.rowcount == 0:
                        raise ValueError(f"Кран с ID {crane_id} не найден")

                self._write_parameter_rows(connection, crane_id, form_data, state)
                connection.execute("DELETE FROM crane_files WHERE crane_id = ?", (crane_id,))
                connection.executemany(
                    "INSERT INTO crane_files (crane_id, file_path, file_name) VALUES (?, ?, ?)",
                    [(crane_id, path, Path(path).name) for path in dict.fromkeys(file_paths)],
                )
        return crane_id

    def search_cranes(self, field: str | None = None, value: str = "") -> list[dict]:
        """Ищет по любому параметру, имеющему отдельную колонку."""
        with closing(self.connect()) as connection:
            columns = ", ".join(f'c."{name}" AS "{name}"' for name in BASE_FIELDS)
            detail_columns = ", ".join(f'd."{name}" AS "{name}"' for name in DETAIL_FIELDS)
            query = (
                "SELECT c.id, c.name, " + columns + ", " + detail_columns
                + " FROM cranes c LEFT JOIN crane_details d ON d.crane_id = c.id"
            )
            params: list[Any] = []
            if value.strip():
                needle = f"%{value.strip()}%"
                if field in FILTER_FIELDS:
                    query += f' WHERE CAST("{field}" AS TEXT) LIKE ?'
                    params.append(needle)
                elif field == "name":
                    query += " WHERE c.name LIKE ?"
                    params.append(needle)
                else:
                    search_columns = ["c.id", "c.name"]
                    search_columns.extend(f'c."{name}"' for name in BASE_FIELDS)
                    search_columns.extend(f'd."{name}"' for name in DETAIL_FIELDS)
                    query += " WHERE " + " OR ".join(
                        f"CAST({column} AS TEXT) LIKE ?" for column in search_columns
                    )
                    params.extend([needle] * len(search_columns))
            query += " ORDER BY c.id DESC"
            return [dict(row) for row in connection.execute(query, params)]

    def get_crane(self, crane_id: int) -> dict | None:
        with closing(self.connect()) as connection:
            row = connection.execute("SELECT * FROM cranes WHERE id = ?", (crane_id,)).fetchone()
            if row is None:
                return None
            data = json.loads(row["form_data_json"] or "{}")
            data.update({field: row[field] for field in BASE_FIELDS})
            detail = connection.execute(
                "SELECT * FROM crane_details WHERE crane_id = ?", (crane_id,)
            ).fetchone()
            if detail:
                data.update({field: detail[field] for field in DETAIL_FIELDS})
            state = data.get("_form_state", {})
            state.update({
                "has_aux_hoist": bool(row["has_aux_hoist"]),
                "speed_unit": row["speed_unit"] or "м/мин",
            })
            data["_form_state"] = state
            data["_file_paths"] = [
                file[0] for file in connection.execute(
                    "SELECT file_path FROM crane_files WHERE crane_id = ? ORDER BY id",
                    (crane_id,),
                )
            ]
            return {"id": row["id"], "name": row["name"], "data": data}
