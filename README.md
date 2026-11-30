# Library Book Catalog & Circulation CLI

A command-line program to manage a library catalog: add, search and remove books, and track borrowing and returns. Data is saved in a local JSON file, so it persists across restarts.

## Features
- Add books (ISBN, title, author, copies) with input validation
- View the full catalog (available / total copies)
- Case-insensitive partial search by title or author
- Remove books (blocked while copies are on loan)
- Borrow and return books, with per-member loan records
- Blocks borrowing when no copies are available
- Auto-saves to `books.json` after every change

## Tech Stack
Python 3, `json`, `dataclasses`, `re`, `pathlib` (no external packages)

## Project Structure
| File | Purpose |
|------|---------|
| `models.py` | `Book` dataclass |
| `storage.py` | Load and save JSON data |
| `library.py` | Business logic and validation |
| `main.py` | Menu and user interaction |
| `books.json` | Sample catalog (10 books) |

## Setup & Run
```bash
git clone https://github.com/<your-username>/library-catalog-cli.git
cd library-catalog-cli
python main.py
```
Requires Python 3.8+.

## Menu Guide
1. Add book  2. View catalog  3. Search  4. Remove book
5. Borrow book  6. Return book  7. View member loans  0. Exit

## Validation Rules
- ISBN: 10 or 13 digits (hyphens allowed)
- Copies: positive whole number
- Title and author: not empty
- No duplicate ISBNs

## Screenshots
_Add terminal screenshots here: catalog view, search, borrow, borrow blocked at 0 copies, restart persistence._
