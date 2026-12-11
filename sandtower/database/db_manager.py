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


def _normalize_form_data(data: dict) -> dict:
    """В JSON стандарты хранятся строкой name, без служебного path."""
    normalized = dict(data)
    for field in DETAIL_FIELDS:
        value = normalized.get(field)
        if field.startswith(("std_", "aux_std_")) and isinstance(value, dict):
            normalized[field] = value.get("name")
    return normalized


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
                    CREATE TABLE IF NOT EXISTS customers (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        property_form TEXT,
                        name TEXT NOT NULL,
                        request_date TEXT,
                        notes TEXT
                    );

                    CREATE TABLE IF NOT EXISTS workshops (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        climate TEXT,
                        temp_min INTEGER,
                        temp_max INTEGER,
                        crane_way_length INTEGER,
                        crane_way_rail TEXT,
                        span REAL,
                        current TEXT,
                        feeding TEXT,
                        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                        updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                    );

                    CREATE TABLE IF NOT EXISTS workshop_customers (
                        workshop_id INTEGER NOT NULL,
                        customer_id INTEGER NOT NULL,
                        PRIMARY KEY (workshop_id, customer_id),
                        FOREIGN KEY (workshop_id) REFERENCES workshops(id) ON DELETE CASCADE,
                        FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE CASCADE
                    );

                    CREATE TABLE IF NOT EXISTS cranes (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        customer_id INTEGER,
                        workshop_id INTEGER REFERENCES workshops(id) ON DELETE SET NULL,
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
                connection.execute(
                    "CREATE INDEX IF NOT EXISTS idx_cranes_workshop_id ON cranes(workshop_id)"
                )
                connection.execute(
                    """CREATE INDEX IF NOT EXISTS idx_workshop_customers_customer_id
                       ON workshop_customers(customer_id)"""
                )
                self._migrate_existing_records(connection)

    @staticmethod
    def _migrate_base_columns(connection: sqlite3.Connection) -> None:
        existing = {row[1] for row in connection.execute("PRAGMA table_info(cranes)")}
        for name, kind in BASE_FIELDS.items():
            if name not in existing:
                connection.execute(f'ALTER TABLE cranes ADD COLUMN "{name}" {kind}')
        if "workshop_id" not in existing:
            connection.execute("ALTER TABLE cranes ADD COLUMN workshop_id INTEGER")

    def _migrate_existing_records(self, connection: sqlite3.Connection) -> None:
        for row in connection.execute("SELECT id, form_data_json FROM cranes").fetchall():
            try:
                data = json.loads(row["form_data_json"] or "{}")
            except (TypeError, json.JSONDecodeError):
                data = {}
            normalized = _normalize_form_data(data)
            if normalized != data:
                connection.execute(
                    "UPDATE cranes SET form_data_json = ? WHERE id = ?",
                    (json.dumps(normalized, ensure_ascii=False, default=_json_default), row["id"]),
                )
            data = normalized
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
        normalized_data = _normalize_form_data(form_data)
        serialized = json.dumps(normalized_data, ensure_ascii=False, default=_json_default)
        state = normalized_data.get("_form_state", {})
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

                self._write_parameter_rows(connection, crane_id, normalized_data, state)
                connection.execute("DELETE FROM crane_files WHERE crane_id = ?", (crane_id,))
                connection.executemany(
                    "INSERT INTO crane_files (crane_id, file_path, file_name) VALUES (?, ?, ?)",
                    [(crane_id, path, Path(path).name) for path in dict.fromkeys(file_paths)],
                )
        return crane_id

    def save_workshop(
        self,
        name: str,
        data: dict,
        workshop_id: int | None = None,
        customer_ids: list[int] | None = None,
    ) -> int:
        """Создаёт или обновляет цех и его связи с заказчиками."""
        values = (
            name,
            data.get("climate"),
            data.get("temp_min"),
            data.get("temp_max"),
            data.get("crane_way_length"),
            data.get("crane_way_rail"),
            data.get("span"),
            data.get("current"),
            data.get("feeding"),
        )
        with closing(self.connect()) as connection:
            with connection:
                if workshop_id is None:
                    cursor = connection.execute(
                        """INSERT INTO workshops
                           (name, climate, temp_min, temp_max, crane_way_length,
                            crane_way_rail, span, current, feeding)
                           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                        values,
                    )
                    workshop_id = int(cursor.lastrowid)
                else:
                    connection.execute(
                        """UPDATE workshops SET name = ?, climate = ?, temp_min = ?,
                           temp_max = ?, crane_way_length = ?, crane_way_rail = ?, span = ?,
                           current = ?, feeding = ?, updated_at = CURRENT_TIMESTAMP
                           WHERE id = ?""",
                        (*values, workshop_id),
                    )
                if customer_ids is not None:
                    connection.execute(
                        "DELETE FROM workshop_customers WHERE workshop_id = ?", (workshop_id,)
                    )
                    connection.executemany(
                        "INSERT INTO workshop_customers (workshop_id, customer_id) VALUES (?, ?)",
                        [(workshop_id, customer_id) for customer_id in dict.fromkeys(customer_ids)],
                    )
                self._apply_workshop_to_cranes(connection, workshop_id)
        return workshop_id

    @staticmethod
    def _apply_workshop_to_cranes(connection: sqlite3.Connection, workshop_id: int) -> None:
        workshop = connection.execute(
            "SELECT * FROM workshops WHERE id = ?", (workshop_id,)
        ).fetchone()
        if workshop is None:
            return
        shop_fields = (
            "climate", "temp_min", "temp_max", "crane_way_length",
            "crane_way_rail", "span", "current", "feeding",
        )
        for crane_row in connection.execute(
            "SELECT id, form_data_json FROM cranes WHERE workshop_id = ?", (workshop_id,)
        ).fetchall():
            try:
                data = json.loads(crane_row["form_data_json"] or "{}")
            except (TypeError, json.JSONDecodeError):
                data = {}
            data.update({field: workshop[field] for field in shop_fields})
            state = data.setdefault("_form_state", {})
            state["current"] = workshop["current"]
            state["feeding"] = workshop["feeding"]
            connection.execute(
                """UPDATE cranes SET span = ?, form_data_json = ?,
                   updated_at = CURRENT_TIMESTAMP WHERE id = ?""",
                (
                    workshop["span"],
                    json.dumps(data, ensure_ascii=False, default=_json_default),
                    crane_row["id"],
                ),
            )

    def search_workshops(self, value: str = "") -> list[dict]:
        with closing(self.connect()) as connection:
            query = "SELECT * FROM workshops"
            params = []
            if value.strip():
                needle = f"%{value.strip()}%"
                query += " WHERE name LIKE ? OR climate LIKE ? OR crane_way_rail LIKE ?"
                params = [needle, needle, needle]
            query += " ORDER BY id DESC"
            return [dict(row) for row in connection.execute(query, params)]

    def get_workshop(self, workshop_id: int) -> dict | None:
        with closing(self.connect()) as connection:
            row = connection.execute(
                "SELECT * FROM workshops WHERE id = ?", (workshop_id,)
            ).fetchone()
            if row is None:
                return None
            data = dict(row)
            data["customer_ids"] = [
                item[0] for item in connection.execute(
                    "SELECT customer_id FROM workshop_customers WHERE workshop_id = ?",
                    (workshop_id,),
                )
            ]
            return data

    def search_cranes(self, field: str | None = None, value: str = "") -> list[dict]:
        """Ищет по любому параметру, имеющему отдельную колонку."""
        with closing(self.connect()) as connection:
            columns = ", ".join(f'c."{name}" AS "{name}"' for name in BASE_FIELDS)
            detail_columns = ", ".join(f'd."{name}" AS "{name}"' for name in DETAIL_FIELDS)
            query = (
                "SELECT c.id, c.name, c.workshop_id, w.name AS workshop_name, "
                + columns + ", " + detail_columns
                + " FROM cranes c LEFT JOIN crane_details d ON d.crane_id = c.id "
                + "LEFT JOIN workshops w ON w.id = c.workshop_id"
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
                    search_columns = ["c.id", "c.name", "w.name"]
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
            workshop = None
            if row["workshop_id"] is not None:
                workshop_row = connection.execute(
                    "SELECT * FROM workshops WHERE id = ?", (row["workshop_id"],)
                ).fetchone()
                if workshop_row:
                    workshop = dict(workshop_row)
                    data.update({
                        "climate": workshop["climate"],
                        "temp_min": workshop["temp_min"],
                        "temp_max": workshop["temp_max"],
                        "crane_way_length": workshop["crane_way_length"],
                        "crane_way_rail": workshop["crane_way_rail"],
                        "span": workshop["span"],
                        "current": workshop["current"],
                        "feeding": workshop["feeding"],
                    })
            return {
                "id": row["id"],
                "name": row["name"],
                "workshop_id": row["workshop_id"],
                "workshop": workshop,
                "data": data,
            }
