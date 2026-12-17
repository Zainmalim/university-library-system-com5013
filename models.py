from datetime import datetime, timedelta


class Book:
    """Represents a library item (book, journal, or media) in the catalogue."""

    def __init__(self, isbn: str, title: str, author: str, year: int, copies: int = 1):
        self.isbn = str(isbn).strip()
        self.title = title.strip() if isinstance(title, str) else ""
        self.author = author.strip() if isinstance(author, str) else ""
        self.year = year
        self.total_copies = max(0, copies)
        self.available_copies = max(0, copies)

    def is_available(self) -> bool:
        return self.available_copies > 0

    def __repr__(self) -> str:
        return (
            f"Book(isbn='{self.isbn}', title='{self.title}', "
            f"author='{self.author}', year={self.year}, "
            f"available={self.available_copies}/{self.total_copies})"
        )


class Loan:
    """Represents an active loan of a book to a university member."""

    def __init__(self, user_id: str, isbn: str, loan_days: int = 14):
        self.user_id = str(user_id).strip()
        self.isbn = str(isbn).strip()
        self.borrow_date = datetime.now()
        self.due_date = self.borrow_date + timedelta(days=loan_days)
        self.returned = False

    def is_overdue(self) -> bool:
        return not self.returned and datetime.now() > self.due_date

    def __repr__(self) -> str:
        status = "Returned" if self.returned else f"Due {self.due_date.strftime('%Y-%m-%d')}"
        return f"Loan(user='{self.user_id}', isbn='{self.isbn}', status='{status}')"
