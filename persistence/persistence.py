import json
from pathlib import Path
from lib.address_book import AddressBook

def save_address_book(file_path: Path, book: AddressBook):
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(book.to_dict(), f, ensure_ascii=False, indent=2)

def load_address_book(file_path: Path) -> AddressBook:
    if not file_path.exists():
        return AddressBook()
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return AddressBook.from_dict(data)
    except json.JSONDecodeError as e:
        raise ValueError("Storage file is corrupted. Please check persistence/address_book.json") from e
    except Exception as e:
        raise ValueError(f"Failed to load saved contacts: {e}") from e