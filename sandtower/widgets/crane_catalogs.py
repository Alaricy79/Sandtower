"""Helpers for choice lists backed by the Crane Excel catalogs."""

from pathlib import Path

from openpyxl import load_workbook

from crane import crane
from .crane_constraints import FIELD_CATALOGS


def load_crane_catalog(field: str) -> list[str]:
    """Return values from the Excel file named by the field's Crane validator."""
    catalog = FIELD_CATALOGS.get(field)
    if not catalog:
        return []
    workbook_path = Path(crane.__file__).resolve().parent / catalog["file"]
    if not workbook_path.is_file():
        return []
    try:
        sheet = load_workbook(workbook_path, read_only=True, data_only=True).active
        rows = sheet.iter_rows(values_only=True)
        headers = next(rows)
        name_column = headers.index(catalog["column"])
        return sorted(
            {str(row[name_column]).strip() for row in rows if row[name_column]},
            key=str.casefold,
        )
    except (OSError, ValueError, StopIteration):
        return []


def load_crane_rail_names(field: str = "crane_way_rail") -> list[str]:
    return load_crane_catalog(field)
