from library_system import LibrarySystem
from models import Book


def seed_sample_data(lib: LibrarySystem) -> None:
    sample_books = [
        Book("9780262033848", "Introduction to Algorithms", "Cormen et al.", 2022, copies=2),
        Book("9780134685991", "Effective Java", "Joshua Bloch", 2018, copies=1),
        Book("9780132350884", "Clean Code", "Robert C. Martin", 2008, copies=3),
        Book("9781491957660", "Designing Data-Intensive Applications", "Martin Kleppmann", 2017, copies=1),
    ]
    for book in sample_books:
        lib.add_book(book)


def main() -> None:
    lib = LibrarySystem()
    seed_sample_data(lib)

    while True:
        print("\n=== University Library Management System ===")
        print("1. List all books (sorted by title)")
        print("2. List all books (sorted by year)")
        print("3. Search book by ISBN")
        print("4. Borrow a book")
        print("5. Return a book")
        print("6. Add a new book")
        print("0. Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            for book in lib.list_sorted_books(key="title"):
                print(" ", book)
        elif choice == "2":
            for book in lib.list_sorted_books(key="year"):
                print(" ", book)
        elif choice == "3":
            isbn = input("Enter ISBN: ").strip()
            book = lib.find_book_by_isbn(isbn)
            print(" ", book if book else "Book not found.")
        elif choice == "4":
            user_id = input("Enter student/user ID: ").strip()
            isbn = input("Enter ISBN: ").strip()
            print(" ", lib.borrow_book(user_id, isbn))
        elif choice == "5":
            user_id = input("Enter student/user ID: ").strip()
            isbn = input("Enter ISBN: ").strip()
            print(" ", lib.return_book(user_id, isbn))
        elif choice == "6":
            isbn = input("ISBN: ").strip()
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            year = int(input("Year: ").strip())
            copies = int(input("Copies: ").strip())
            lib.add_book(Book(isbn, title, author, year, copies))
            print("  Book added.")
        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
