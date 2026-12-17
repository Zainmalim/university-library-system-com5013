from collections import deque
from hash_table import HashTable
from models import Book, Loan


def merge_sort(items: list[Book], key: str = "title", reverse: bool = False) -> list[Book]:
    """Sort a list of Book objects using Merge Sort.

    Time complexity: O(n log n) in best, average, and worst cases.
    Space complexity: O(n).
    """
    if len(items) <= 1:
        return items

    mid = len(items) // 2
    left = merge_sort(items[:mid], key=key, reverse=reverse)
    right = merge_sort(items[mid:], key=key, reverse=reverse)

    return _merge(left, right, key, reverse)


def _merge(left: list[Book], right: list[Book], key: str, reverse: bool) -> list[Book]:
    result: list[Book] = []
    i = j = 0

    while i < len(left) and j < len(right):
        left_val = getattr(left[i], key, "")
        right_val = getattr(right[j], key, "")

        # Normalise strings for case-insensitive comparison
        if isinstance(left_val, str) and isinstance(right_val, str):
            left_val = left_val.lower()
            right_val = right_val.lower()

        condition = left_val >= right_val if reverse else left_val <= right_val
        if condition:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


class LibrarySystem:
    """Core University Library Management System.

    Uses a custom Hash Table (separate chaining) for O(1) average ISBN lookup,
    Merge Sort for guaranteed O(n log n) catalogue sorting, and FIFO queues
    for O(1) reservation waitlist handling.
    """

    def __init__(self, capacity: int = 1024):
        self.catalogue = HashTable(capacity=capacity)
        self.active_loans: list[Loan] = []
        self.waitlists: dict[str, deque[str]] = {}

    def add_book(self, book: Book) -> None:
        """Add or update a book in the catalogue."""
        self.catalogue.insert(book.isbn, book)

    def find_book_by_isbn(self, isbn: str) -> Book | None:
        """Retrieve a book by ISBN in O(1) average time."""
        return self.catalogue.get(str(isbn).strip())

    def remove_book(self, isbn: str) -> bool:
        """Delete a book from the catalogue by ISBN."""
        return self.catalogue.delete(str(isbn).strip())

    def borrow_book(self, user_id: str, isbn: str, loan_days: int = 14) -> str:
        """Borrow a book if available, otherwise add the user to its FIFO waitlist."""
        isbn = str(isbn).strip()
        user_id = str(user_id).strip()
        book = self.find_book_by_isbn(isbn)

        if book is None:
            return f"Book with ISBN '{isbn}' not found."

        if book.is_available():
            book.available_copies -= 1
            loan = Loan(user_id=user_id, isbn=isbn, loan_days=loan_days)
            self.active_loans.append(loan)
            return f"Loan approved for '{user_id}'. Due: {loan.due_date.strftime('%Y-%m-%d')}."

        if isbn not in self.waitlists:
            self.waitlists[isbn] = deque()
        if user_id not in self.waitlists[isbn]:
            self.waitlists[isbn].append(user_id)
        return f"No copies available. '{user_id}' added to waitlist (position {len(self.waitlists[isbn])})."

    def return_book(self, user_id: str, isbn: str) -> str:
        """Return a borrowed book and notify the next user in the waitlist if one exists."""
        isbn = str(isbn).strip()
        user_id = str(user_id).strip()
        book = self.find_book_by_isbn(isbn)

        if book is None:
            return f"Book with ISBN '{isbn}' not found."

        for loan in self.active_loans:
            if loan.user_id == user_id and loan.isbn == isbn and not loan.returned:
                loan.returned = True
                book.available_copies += 1

                if isbn in self.waitlists and self.waitlists[isbn]:
                    next_user = self.waitlists[isbn].popleft()
                    return (
                        f"Book returned by '{user_id}'. "
                        f"Next in waitlist: '{next_user}' has been notified."
                    )
                return f"Book returned by '{user_id}'."

        return f"No active loan found for user '{user_id}' and ISBN '{isbn}'."

    def list_sorted_books(self, key: str = "title", reverse: bool = False) -> list[Book]:
        """Return all books sorted by title, author, year, or isbn using Merge Sort."""
        all_books = self.catalogue.get_all_values()
        return merge_sort(all_books, key=key, reverse=reverse)
