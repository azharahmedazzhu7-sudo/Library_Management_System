from library import Library

MENU = """
Library Management System
-------------------------
1. Add a new book
2. List all books
3. Search books by title or author
4. Borrow a book
5. Return a book
6. Quit
"""


def prompt_int(message: str, min_value: int = None, max_value: int = None) -> int:
    while True:
        try:
            value = int(input(message).strip())
            if min_value is not None and value < min_value:
                print(f"Enter a number greater than or equal to {min_value}.")
                continue
            if max_value is not None and value > max_value:
                print(f"Enter a number less than or equal to {max_value}.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")


def main() -> None:
    library = Library.load()

    while True:
        print(MENU)
        choice = prompt_int("Choose an option: ", 1, 6)

        if choice == 1:
            title = input("Book title: ").strip()
            author = input("Author name: ").strip()
            year = prompt_int("Publication year: ", 0)
            copies = prompt_int("Number of copies: ", 1)
            book = library.add_book(title, author, year, copies)
            library.save()
            print(f"Added book #{book.id}: {book.title} by {book.author}")

        elif choice == 2:
            books = library.list_books()
            if not books:
                print("No books found in the library.")
            else:
                for book in books:
                    print(
                        f"[{book.id}] {book.title} by {book.author} ({book.year}) "
                        f"- {book.available_copies}/{book.total_copies} available"
                    )

        elif choice == 3:
            query = input("Enter title or author to search: ").strip()
            results = library.search_books(query)
            if not results:
                print("No books matched your search.")
            else:
                for book in results:
                    print(
                        f"[{book.id}] {book.title} by {book.author} ({book.year}) "
                        f"- {book.available_copies}/{book.total_copies} available"
                    )

        elif choice == 4:
            book_id = prompt_int("Enter book ID to borrow: ", 1)
            if library.borrow_book(book_id):
                library.save()
                print("Book borrowed successfully.")
            else:
                print("Unable to borrow book. It may be unavailable or not exist.")

        elif choice == 5:
            book_id = prompt_int("Enter book ID to return: ", 1)
            if library.return_book(book_id):
                library.save()
                print("Book returned successfully.")
            else:
                print("Unable to return book. Check the book ID or its borrowed status.")

        elif choice == 6:
            print("Exiting. Goodbye!")
            break

        print()


if __name__ == "__main__":
    main()
