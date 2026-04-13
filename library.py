import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, List, Optional

DATA_FILE = Path("library_data.json")

@dataclass
class Book:
    id: int
    title: str
    author: str
    year: int
    total_copies: int
    available_copies: int

    def to_dict(self) -> Dict:
        return asdict(self)

    @staticmethod
    def from_dict(data: Dict) -> "Book":
        return Book(
            id=data["id"],
            title=data["title"],
            author=data["author"],
            year=data["year"],
            total_copies=data["total_copies"],
            available_copies=data["available_copies"],
        )

class Library:
    def __init__(self):
        self.books: Dict[int, Book] = {}
        self.next_id = 1

    def add_book(self, title: str, author: str, year: int, copies: int) -> Book:
        book = Book(
            id=self.next_id,
            title=title.strip(),
            author=author.strip(),
            year=year,
            total_copies=copies,
            available_copies=copies,
        )
        self.books[self.next_id] = book
        self.next_id += 1
        return book

    def list_books(self) -> List[Book]:
        return list(self.books.values())

    def search_books(self, query: str) -> List[Book]:
        query_lower = query.strip().lower()
        return [
            book
            for book in self.books.values()
            if query_lower in book.title.lower() or query_lower in book.author.lower()
        ]

    def borrow_book(self, book_id: int) -> bool:
        book = self.books.get(book_id)
        if book and book.available_copies > 0:
            book.available_copies -= 1
            return True
        return False

    def return_book(self, book_id: int) -> bool:
        book = self.books.get(book_id)
        if book and book.available_copies < book.total_copies:
            book.available_copies += 1
            return True
        return False

    def get_book(self, book_id: int) -> Optional[Book]:
        return self.books.get(book_id)

    def save(self) -> None:
        data = {
            "next_id": self.next_id,
            "books": [book.to_dict() for book in self.books.values()],
        }
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)

    @classmethod
    def load(cls) -> "Library":
        library = cls()
        if DATA_FILE.exists():
            with DATA_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)
                library.next_id = data.get("next_id", 1)
                for book_data in data.get("books", []):
                    book = Book.from_dict(book_data)
                    library.books[book.id] = book
        return library
