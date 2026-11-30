"""Business logic only - no input() or print() here."""
import re
from models import Book


def valid_isbn(isbn):
    digits = isbn.replace("-", "").replace(" ", "")
    return bool(re.fullmatch(r"\d{9}[\dXx]|\d{13}", digits))


def clean_isbn(isbn):
    return isbn.replace("-", "").replace(" ", "").upper()


class Library:
    def __init__(self, books, loans):
        self.books = books
        self.loans = loans

    def add_book(self, isbn, title, author, copies):
        if not valid_isbn(isbn):
            raise ValueError("ISBN must be 10 or 13 digits.")
        if not title.strip():
            raise ValueError("Title cannot be empty.")
        if not author.strip():
            raise ValueError("Author cannot be empty.")
        if copies <= 0:
            raise ValueError("Copies must be a positive number.")
        isbn = clean_isbn(isbn)
        if isbn in self.books:
            raise ValueError("A book with this ISBN already exists.")
        self.books[isbn] = Book(isbn, title.strip(), author.strip(), copies, copies)

    def search(self, query):
        q = query.strip().lower()
        return [b for b in self.books.values()
                if q in b.title.lower() or q in b.author.lower()]

    def remove_book(self, isbn):
        isbn = clean_isbn(isbn)
        if isbn not in self.books:
            raise ValueError("Book not found.")
        if any(isbn in items for items in self.loans.values()):
            raise ValueError("Cannot remove: copies are currently borrowed.")
        del self.books[isbn]

    def borrow(self, isbn, member):
        isbn = clean_isbn(isbn)
        if not member.strip():
            raise ValueError("Member name cannot be empty.")
        book = self.books.get(isbn)
        if book is None:
            raise ValueError("Book not found.")
        if book.available == 0:
            raise ValueError("No copies available right now.")
        book.available -= 1
        self.loans.setdefault(member.strip(), []).append(isbn)

    def return_book(self, isbn, member):
        isbn = clean_isbn(isbn)
        member = member.strip()
        if isbn not in self.loans.get(member, []):
            raise ValueError("This member has not borrowed that book.")
        self.loans[member].remove(isbn)
        if not self.loans[member]:
            del self.loans[member]
        self.books[isbn].available += 1
