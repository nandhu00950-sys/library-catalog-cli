import json
from pathlib import Path
from models import Book

DATA_FILE = Path(__file__).with_name("books.json")


def load():
    """Return (books, loans). books: dict isbn->Book, loans: dict member->[isbn]."""
    if not DATA_FILE.exists():
        return {}, {}
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        print("Warning: data file is corrupted. Starting empty.")
        return {}, {}
    books = {b["isbn"]: Book(**b) for b in data.get("books", [])}
    return books, data.get("loans", {})


def save(books, loans):
    data = {"books": [b.to_dict() for b in books.values()], "loans": loans}
    DATA_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
