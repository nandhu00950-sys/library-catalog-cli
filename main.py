import storage
from library import Library

MENU = """
===== Library Catalog =====
1. Add book
2. View catalog
3. Search (title/author)
4. Remove book
5. Borrow book
6. Return book
7. View member loans
0. Exit
"""


def show(books):
    if not books:
        print("No books found.")
        return
    print(f"{'ISBN':<15}{'Title':<32}{'Author':<22}Avail/Total")
    for b in books:
        print(f"{b.isbn:<15}{b.title[:30]:<32}{b.author[:20]:<22}{b.available}/{b.copies}")


def ask_int(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        raise ValueError("Please enter a whole number.")


def main():
    books, loans = storage.load()
    lib = Library(books, loans)
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                lib.add_book(input("ISBN: "), input("Title: "),
                             input("Author: "), ask_int("Copies: "))
                print("Book added.")
            elif choice == "2":
                show(sorted(lib.books.values(), key=lambda b: b.title.lower()))
            elif choice == "3":
                show(lib.search(input("Search: ")))
            elif choice == "4":
                lib.remove_book(input("ISBN: "))
                print("Book removed.")
            elif choice == "5":
                lib.borrow(input("ISBN: "), input("Member name: "))
                print("Book issued.")
            elif choice == "6":
                lib.return_book(input("ISBN: "), input("Member name: "))
                print("Book returned.")
            elif choice == "7":
                name = input("Member name: ").strip()
                print(lib.loans.get(name, "No active loans."))
            elif choice == "0":
                storage.save(lib.books, lib.loans)
                print("Saved. Goodbye!")
                break
            else:
                print("Invalid choice.")
                continue
        except ValueError as e:
            print(f"Error: {e}")
            continue
        storage.save(lib.books, lib.loans)  # save after every change


if __name__ == "__main__":
    main()
