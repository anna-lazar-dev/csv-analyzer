import csv
from pathlib import Path

def load_csv(path: Path) -> list[dict]:
    if not path.exists():
        raise FileNotFoundError("Файл не найден.")

    with path.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)

def filter_rows(rows: list[dict], column: str, value: str) -> list[dict]:
    return [r for r in rows if r.get(column) == value]
