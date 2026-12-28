import sqlite3
from pathlib import Path

DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent / "data" / "sandtower.db"


def get_connection(db_path: str | Path = DEFAULT_DB_PATH) -> sqlite3.Connection:
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def _ensure_columns(conn: sqlite3.Connection, table_name: str, columns: dict[str, str]):
    """Проверяет наличие колонок в существующей таблице и добавляет недостающие."""
    existing = {row["name"] for row in conn.execute(f"PRAGMA table_info({table_name})").fetchall()}
    for col_name, col_def in columns.items():
        if col_name not in existing:
            conn.execute(f"ALTER TABLE {table_name} ADD COLUMN {col_name} {col_def};")


def init_database(db_path: str | Path = DEFAULT_DB_PATH):
    """Создаёт и мигрирует полную структуру таблиц проекта Sandtower."""
    with get_connection(db_path) as conn:
        # 1. Цеха и площадки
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
                created_at TEXT DEFAULT '',
                updated_at TEXT DEFAULT ''
            )
        """)
        _ensure_columns(conn, "shops", {
            "current_type": "TEXT DEFAULT ''",
            "feeding_scheme_id": "TEXT DEFAULT ''",
            "feeding_params_json": "TEXT DEFAULT '{}'",
            "files_json": "TEXT DEFAULT '[]'",
            "created_at": "TEXT DEFAULT ''",
            "updated_at": "TEXT DEFAULT ''",
        })

        # 2. Заказчики (юр. лица)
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
        _ensure_columns(conn, "customers", {
            "ownership": "TEXT DEFAULT ''",
            "files_json": "TEXT DEFAULT '[]'",
            "created_at": "TEXT DEFAULT ''",
            "updated_at": "TEXT DEFAULT ''",
        })

        # 3. Связь Многие-ко-Многим: Цех <-> Заказчик
        conn.execute("""
            CREATE TABLE IF NOT EXISTS shop_customers (
                shop_id INTEGER NOT NULL,
                customer_id INTEGER NOT NULL,
                PRIMARY KEY (shop_id, customer_id),
                FOREIGN KEY (shop_id) REFERENCES shops(id) ON DELETE CASCADE,
                FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE CASCADE
            )
        """)

        # 4. Тендеры и заявки (Один-ко-Многим от Заказчика)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tenders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER,
                number TEXT NOT NULL DEFAULT '',
                title TEXT NOT NULL DEFAULT '',
                tender_date TEXT DEFAULT '',
                status TEXT DEFAULT 'Новый',
                files_json TEXT DEFAULT '[]',
                created_at TEXT DEFAULT '',
                updated_at TEXT DEFAULT '',
                FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE CASCADE
            )
        """)
        _ensure_columns(conn, "tenders", {
            "customer_id": "INTEGER",
            "number": "TEXT NOT NULL DEFAULT ''",
            "title": "TEXT NOT NULL DEFAULT ''",
            "tender_date": "TEXT DEFAULT ''",
            "status": "TEXT DEFAULT 'Новый'",
            "files_json": "TEXT DEFAULT '[]'",
            "created_at": "TEXT DEFAULT ''",
            "updated_at": "TEXT DEFAULT ''",
        })
        # Проверяем, не остался ли в старой таблице tenders чужой FOREIGN KEY или workshop_id NOT NULL
        fk_list = conn.execute("PRAGMA foreign_key_list(tenders)").fetchall()
        t_cols = {r["name"]: r for r in conn.execute("PRAGMA table_info(tenders)").fetchall()}
        has_bad_fk = any(fk["table"] != "customers" for fk in fk_list)
        has_old_workshop = "workshop_id" in t_cols and t_cols["workshop_id"]["notnull"]

        if has_bad_fk or has_old_workshop:
            conn.execute("PRAGMA foreign_keys = OFF;")
            conn.execute("ALTER TABLE tenders RENAME TO tenders_old;")
            conn.execute("""
                CREATE TABLE tenders (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer_id INTEGER,
                    number TEXT NOT NULL DEFAULT '',
                    title TEXT NOT NULL DEFAULT '',
                    tender_date TEXT DEFAULT '',
                    status TEXT DEFAULT 'Новый',
                    files_json TEXT DEFAULT '[]',
                    created_at TEXT DEFAULT '',
                    updated_at TEXT DEFAULT '',
                    FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE CASCADE
                )
            """)
            title_expr = "COALESCE(NULLIF(title, ''), name)" if "name" in t_cols else "title"
            conn.execute(f"""
                INSERT INTO tenders (id, customer_id, number, title, tender_date, status, files_json, created_at, updated_at)
                SELECT id,
                       CASE WHEN customer_id IN (SELECT id FROM customers) THEN customer_id ELSE NULL END,
                       COALESCE(number, ''),
                       COALESCE({title_expr}, ''),
                       COALESCE(tender_date, ''),
                       COALESCE(status, 'Новый'),
                       COALESCE(files_json, '[]'),
                       COALESCE(created_at, ''),
                       COALESCE(updated_at, '')
                FROM tenders_old
            """)
            conn.execute("DROP TABLE tenders_old;")
            conn.execute("PRAGMA foreign_keys = ON;")

        # 5. Краны (Один-ко-Многим от Тендера + привязка к Цеху)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS cranes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tender_id INTEGER,
                shop_id INTEGER,
                name TEXT NOT NULL DEFAULT '',
                crane_type TEXT DEFAULT '',
                capacity REAL DEFAULT 0.0,
                span REAL DEFAULT 0.0,
                files_json TEXT DEFAULT '[]',
                created_at TEXT DEFAULT '',
                updated_at TEXT DEFAULT '',
                FOREIGN KEY (tender_id) REFERENCES tenders(id) ON DELETE CASCADE,
                FOREIGN KEY (shop_id) REFERENCES shops(id) ON DELETE SET NULL
            )
        """)
        _ensure_columns(conn, "cranes", {
            "tender_id": "INTEGER",
            "shop_id": "INTEGER",
            "name": "TEXT NOT NULL DEFAULT ''",
            "crane_type": "TEXT DEFAULT ''",
            "capacity": "REAL DEFAULT 0.0",
            "span": "REAL DEFAULT 0.0",
            "files_json": "TEXT DEFAULT '[]'",
            "created_at": "TEXT DEFAULT ''",
            "updated_at": "TEXT DEFAULT ''",
        })

        # Индексы для быстрой выборки деревьев профиля
        conn.execute("CREATE INDEX IF NOT EXISTS idx_tenders_customer ON tenders(customer_id);")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_cranes_tender ON cranes(tender_id);")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_cranes_shop ON cranes(shop_id);")

                # Связь Многие-ко-Многим: Тендер <-> Цех
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tender_shops (
                tender_id INTEGER NOT NULL,
                shop_id INTEGER NOT NULL,
                PRIMARY KEY (tender_id, shop_id),
                FOREIGN KEY (tender_id) REFERENCES tenders(id) ON DELETE CASCADE,
                FOREIGN KEY (shop_id) REFERENCES shops(id) ON DELETE CASCADE
            )
        """)


if __name__ == "__main__":
    init_database()
    print("База данных успешно инициализирована:", DEFAULT_DB_PATH)
